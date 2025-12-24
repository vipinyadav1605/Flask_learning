from flask import Flask, jsonify, request, render_template, redirect, url_for, sessio
app = Flask(__name__)
app.secret_key = "secret123"
expenses = []
@app.route('/data', methods=['GET'])
def get_data():
    return jsonify({
        'name': 'Flask Learning App',
        'version': '1.0',
        'description': 'A simple Flask application for learning purposes.'
    })
@app.route('/', methods=['GET'])
@app.route('/login', methods=['GET'])
def login_page():
    return render_template('login.html')
@app.route('/login', methods=['POST'])
def login_user():
    username = request.form.get('username')
    password = request.form.get('password')
    if username and password:
        session['user'] = username
        return redirect(url_for('home'))
    return redirect(url_for('login_page'))
@app.route('/register', methods=['GET'])
def register_page():
    return render_template('register.html')


@app.route('/register', methods=['POST'])
def register_user():
    username = request.form.get('username')
    email = request.form.get('email')
    password = request.form.get('password')

    return redirect(url_for('login_page'))
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login_page'))
@app.route('/home')
def home():
    if 'user' not in session:
        return redirect(url_for('login_page'))

    return render_template('home.html', expenses=expenses)
@app.route('/add-expense', methods=['POST'])
def add_expense():
    if 'user' not in session:
        return redirect(url_for('login_page'))

    expenses.append({
        'title': request.form.get('title'),
        'amount': request.form.get('amount'),
        'category': request.form.get('category'),
        'date': 'Today'
    })
    return redirect(url_for('home'))
if __name__ == "__main__":
    app.run(debug=True)
