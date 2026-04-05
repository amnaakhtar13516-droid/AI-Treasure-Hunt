# =============================
# AI Treasure Hunt - Professional Website (Flask)
# =============================

from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'secret123'

# Difficulty settings
levels = {
    'easy': (1, 20, 10),
    'medium': (1, 50, 7),
    'hard': (1, 100, 5)
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start():
    level = request.form['level']
    low, high, attempts = levels[level]

    session['treasure'] = random.randint(low, high)
    session['attempts'] = attempts
    session['score'] = 100
    session['level'] = level

    return redirect(url_for('game'))

@app.route('/game', methods=['GET', 'POST'])
def game():
    message = ''

    if request.method == 'POST':
        guess = int(request.form['guess'])
        treasure = session['treasure']

        if guess == treasure:
            return render_template('result.html', win=True, score=session['score'])

        elif abs(guess - treasure) <= 3:
            message = '🔥 Very Close!'
        elif guess < treasure:
            message = '⬆️ Go Higher'
        else:
            message = '⬇️ Go Lower'

        session['attempts'] -= 1
        session['score'] -= 10

        if session['attempts'] == 0:
            return render_template('result.html', win=False, treasure=treasure)

    return render_template('game.html', message=message, attempts=session['attempts'], score=session['score'])

if __name__ == '__main__':
    # Fix for multiprocessing error (especially in limited environments like VS Code portable / online Python)
    app.run(debug=False, use_reloader=False)


# =============================
# Templates (create folder: templates)
# =============================

# ---------- index.html ----------
"""
<!DOCTYPE html>
<html>
<head>
<title>AI Treasure Hunt</title>
<style>
body{font-family:Arial;background:#0f172a;color:white;text-align:center}
.header{padding:20px;font-size:30px;font-weight:bold}
.card{background:#1e293b;padding:30px;border-radius:15px;width:300px;margin:auto}
button{padding:10px 20px;border:none;border-radius:10px;background:#38bdf8;color:black}
</style>
</head>
<body>
<div class="header">🎮 AI Treasure Hunt</div>
<div class="card">
<form action="/start" method="post">
<select name="level">
<option value="easy">Easy</option>
<option value="medium">Medium</option>
<option value="hard">Hard</option>
</select><br><br>
<button type="submit">Start Game</button>
</form>
</div>
</body>
</html>
"""

# ---------- game.html ----------
"""
<!DOCTYPE html>
<html>
<head>
<title>Game</title>
<style>
body{font-family:Arial;background:#020617;color:white;text-align:center}
.card{margin-top:50px}
input{padding:10px;border-radius:10px}
button{padding:10px 20px;background:#22c55e;border:none;border-radius:10px}
</style>
</head>
<body>
<h1>🎯 Guess the Treasure</h1>
<p>Attempts: {{attempts}} | Score: {{score}}</p>
<form method="post">
<input type="number" name="guess" required>
<button>Submit</button>
</form>
<p>{{message}}</p>
</body>
</html>
"""

# ---------- result.html ----------
"""
<!DOCTYPE html>
<html>
<head>
<title>Result</title>
<style>
body{font-family:Arial;background:black;color:white;text-align:center}
</style>
</head>
<body>
{% if win %}
<h1>🎉 You Won!</h1>
<p>Score: {{score}}</p>
{% else %}
<h1>❌ Game Over</h1>
<p>Treasure was: {{treasure}}</p>
{% endif %}
<a href="/">Play Again</a>
</body>
</html>
"""
