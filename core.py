from flask import Flask, request, abort, redirect, url_for, render_template, session #pip install flask
from markupsafe import escape
from databases import Database

app = Flask(__name__) 
app.secret_key = "change-me"

numbers = [number for number in range(20) if number % 2 == 0]

products = {"Bread": 35, "Milk": 101, "Apples": 75}

tags = set(["python", "flask", "python", "data", "flask"])

point = (10, 20)

squares_loop = []
for number in range(1, 6):
    squares_loop.append(number ** 2)
squares_comprehension = [number ** 2 for number in range(1, 6)]


def print_examples():
    print("1. Even numbers:", numbers)
    print("2. Products and Prices:")
    for product, price in products.items():
        print(f"{product}: {price} rubles")
    print("3. A set without duplicates: ", tags)
    print("'python' is in the set: ", "python" in tags)
    print("4. Coordinates: ", point)
    try:
        point[0] = 99
    except TypeError as error:
        print("Tuples are immutable: ", error)
    print("5. Squares (loop) ", squares_loop)
    print("Squares (comprehension): ", squares_comprehension)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    user_login = request.form.get('log_name', '').strip()
    user_password = request.form.get('log_pass', '')
    if db.select_users(user_login, user_password) is not None:
        return "Successful login"
    else:
        return render_template('login.html', error='Incorrect username or password')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    email = request.form.get('reg_email', '').strip()
    password = request.form.get('reg_pass', '')

    # Error when submitting empty fields
    if not email or not password:
        return render_template(
            'register.html',
            error='Fill in the email and password fields')
    try:
        db.create_user(email, password)
    except Exception:
            return render_template(
                'register.html',
                error='A user with this email address is already registered'
            )

    session['user_email'] = email
    return render_template('profile.html', email=email)


if __name__ == '__main__':
    print_examples()
    db = Database('localhost', 'root', 'root', 'flask_auth')
    app.run(host='0.0.0.0', port=15000, debug=True)
