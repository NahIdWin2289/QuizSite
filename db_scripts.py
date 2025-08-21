import sqlite3
db_name = 'quiz.sqlite'
conn = None
curor = None
list_quiz = quizes = [
        ('Своя игра', ),
        ('Кто хочет стать миллионером?', ),
        ('Самый умный', )]
list_questions = [
        ('Сколько месяцев в году имеют 28 дней?', 'Все', 'Один', 'Ни одного', 'Два'),
        ('Каким станет зеленый утес, если упадет в Красное море?', 'Мокрым', 'Красным', 'Не изменится', 'Фиолетовым'),
        ('Какой рукой лучше размешивать чай?', 'Ложкой', 'Правой', 'Левой', 'Любой'),
        ('Что не имеет длины, глубины, ширины, высоты, а можно измерить?', 'Время', 'Глупость', 'Море', 'Воздух'),
        ('Когда сетью можно вытянуть воду?', 'Когда вода замерзла', 'Когда нет рыбы', 'Когда уплыла золотая рыбка', 'Когда сеть порвалась'),
        ('Что больше слона и ничего не весит?', 'Тень слона', 'Воздушный шар', 'Парашют', 'Облако')]
def open():
    global conn, cursor
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

def close():
    cursor.close()
    conn.close()

def do(query):
    cursor.execute(query)
    conn.commit()

def clear_db():
    ''' удаляет все таблицы '''
    open()
    query = '''DROP TABLE IF EXISTS quiz_content'''
    do(query)
    query = '''DROP TABLE IF EXISTS question'''
    do(query)
    query = '''DROP TABLE IF EXISTS quiz'''
    do(query)
    close()

    
def create():
    open()
    query = '''CREATE TABLE IF NOT EXISTS quiz (id INTEGER PRIMARY KEY, name VARCHAR)'''
    do(query)
    query = '''CREATE TABLE IF NOT EXISTS question (id INTEGER PRIMARY KEY, question VARCHAR, answer VARCHAR, wrong1 VARCHAR, wrong2 VARCHAR, wrong3 VARCHAR)'''
    do(query)
    query = '''CREATE TABLE IF NOT EXISTS quiz_content (id INTEGER PRIMARY KEY, quiz_id INTEGER, question_id INTEGER, FOREIGN KEY (quiz_id) REFERENCES quiz (id), FOREIGN KEY (question_id) REFERENCES question (id))'''
    do(query)
    cursor.execute('''PRAGMA foreign_keys = on''')
    close()

def show(table):
    query = 'SELECT * FROM ' + table
    open()
    cursor.execute(query)
    print(cursor.fetchall())
    close()

def show_tables():
    show('question')
    show('quiz')
    show('quiz_content')

def at_quiz():
    open()
    cursor.executemany('''INSERT INTO quiz (name) VALUES (?)''', list_quiz)
    conn.commit()
    close()

def at_cuestion():
    open()
    cursor.executemany('''INSERT INTO question (question, answer, wrong1, wrong2, wrong3) VALUES (?,?,?,?,?)''', list_questions)
    conn.commit()
    close()

def links():
    open()
    query = '''INSERT INTO quiz_content (quiz_id, question_id) VALUES (?,?)'''
    answer = input("Добавить связь (y/n)")
    while answer != 'n':
        quiz_id = int(input("id викторины: "))
        question_id = int(input("id вопроса: "))
        cursor.execute(query, [quiz_id, question_id])
        conn.commit()
        answer = input("Добавить связь (y / n)")
    close()

def get_question_after(question_id = 0, quiz_id=1):
    open()
    query = '''SELECT quiz_content.id, question.question, question.answer, question.wrong1, question.wrong2, question.wrong3
    FROM quiz_content, question WHERE quiz_content.question_id == question.id AND quiz_content.id > (?) AND quiz_content.quiz_id == (?) ORDER BY quiz_content.id'''
    cursor.execute(query, [question_id, quiz_id])
    conn.commit()
    answer = cursor.fetchone()
    close()
    return answer

def all_quiz():
    open()
    query = '''SELECT * FROM quiz ORDER BY id'''
    cursor.execute(query)
    conn.commit()
    answer = cursor.fetchall()
    close()
    return answer

def check_answer(quest_id, answer):
    query = '''SELECT question.answer
    FROM quiz_content, question 
    WHERE quiz_content.id = ?
    AND quiz_content.question_id = question.id'''
    open()
    cursor.execute(query, str(quest_id))
    result = cursor.fetchone()
    close()
    if answer == result[0]:
        return True
    else:
        return False
def main():
    # clear_db()
    # create()
    # at_quiz()
    # at_cuestion()
    # links()
    # show_tables()
    # get_question_after(0, 3)
    pass
if __name__ == "__main__":
    main()
