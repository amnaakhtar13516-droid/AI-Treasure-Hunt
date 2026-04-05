# =============================
# AI Treasure Hunt - WEBSITE VERSION (Flask)
# =============================

from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'secret123'

levels = {
    'easy': (1, 20, 10),
    'medium': (1, 50, 7),
    'hard': (1, 100, 5)
}

@app.route('/')
def home():
    return """
    <h1 style='text-align:center'>🎮 AI Treasure Hunt</h1>
    <form method='post' action='/start' style='text-align:center'>
        <select name='level'>
            <option value='easy'>Easy</option>
            <option value='medium'>Medium</option>
            <option value='hard'>Hard</option>
        </select>
        <br><br>
        <button type='submit'>Start Game</button>
    </form>
    """

@app.route('/start', methods=['POST'])
def start():
    level = request.form['level']
    low, high, attempts = levels[level]

    session['treasure'] = random.randint(low, high)
    session['attempts'] = attempts
    session['score'] = 100

    return redirect(url_for('game'))

@app.route('/game', methods=['GET', 'POST'])
def game():
    message = ''

    if request.method == 'POST':
        guess = int(request.form['guess'])
        treasure = session['treasure']

        if guess == treasure:
            return f"<h1>🎉 You Won! Score: {session['score']}</h1><a href='/'>Play Again</a>"

        elif abs(guess - treasure) <= 3:
            message = '🔥 Very Close!'
        elif guess < treasure:
            message = '⬆️ Go Higher'
        else:
            message = '⬇️ Go Lower'

        session['attempts'] -= 1
        session['score'] -= 10

        if session['attempts'] == 0:
            return f"<h1>❌ Game Over! Treasure was {treasure}</h1><a href='/'>Try Again</a>"

    return f"""
    <h1>🎯 Guess the Treasure</h1>
    <p>Attempts: {session.get('attempts')} | Score: {session.get('score')}</p>
    <form method='post'>
        <input type='number' name='guess' required>
        <button>Submit</button>
    </form>
    <p>{message}</p>
    """

if __name__ == '__main__':
    app.run(debug=False)
