from flask import redirect, url_for, Flask, session, request, render_template
from random import randint, shuffle
from db_scripts import get_question_after, all_quiz, check_answer
import os
folder = os.getcwd()
def index():
    session['total'] = 0
    session['answer'] = 0
    if request.method == 'GET':
        session['random_id'] = randint(1, 3)
        session['qeustion_number'] = 0
        spisok = all_quiz()
        return render_template('start.html', spisok = spisok)
    elif request.method == 'POST':
        session['random_id'] = request.form.get('quiz')
        session['qeustion_number'] = 0
        return redirect(url_for('test'))


def save_answers():
    answer = request.form.get('ans_text')
    quest_id = request.form.get('q_id')
    session['question_number'] = quest_id
    session['total'] += 1
    print(session['total'])
    if check_answer(quest_id, answer):
        session['answer'] += 1
    


def test():
    question = get_question_after(session['qeustion_number'], session['random_id'])
    if request.method == "POST":
            save_answers()
    if question == None or len(question) == 0:
        return redirect(url_for('result'))
    else:
        session['qeustion_number'] = question[0]
        answers_list = [question[2], question[3], question[4], question[5]]
        shuffle(answers_list)
        return render_template('test.html', question = question[1], quest_id = question[0], answers_list = answers_list)
    
def result():
    return render_template('result.html', ansver = session['answer'], total = session['total'])

app = Flask(__name__, template_folder=folder, static_folder=folder) 

app.add_url_rule('/', 'index', index, methods=['POST', 'GET'])
app.add_url_rule('/test', 'test', test, methods=['POST', 'GET'])
app.add_url_rule('/result', 'result', result)
app.config['SECRET_KEY'] = '22899822'
app.run()
