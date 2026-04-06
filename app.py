from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

questions = [
    {
        "question": "What is Python?",
        "options": ["Snake", "Programming Language", "Game", "Car"],
        "answer": "Programming Language"
    },
    {
        "question": "Which is used for web?",
        "options": ["Django", "HTML", "Both", "None"],
        "answer": "Both"
    }
]

score = 0
q_index = 0

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    global q_index, score

    if request.method == 'POST':
        selected = request.form.get("option")
        if selected == questions[q_index]["answer"]:
            score += 1
        q_index += 1

    if q_index >= len(questions):
        return redirect(url_for('result'))

    return render_template('quiz.html', q=questions[q_index])

@app.route('/result')
def result():
    global score, q_index
    final_score = score
    score = 0
    q_index = 0
    return render_template('result.html', score=final_score)

if __name__ == '__main__':
    app.run(debug=True)