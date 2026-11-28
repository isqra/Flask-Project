from flask import Flask, request, abort, redirect, url_for, render_template #pip install flask
from markupsafe import escape
from databases import Database

app = Flask(__name__) 
app.secret_key = "change-me"

numbers = [number for number in range(20) if number % 2 == 0]

products = {"Хлеб": 35, "Молоко": 101, "Яблоки": 75}

tags = set(["python", "flask", "python", "данные", "flask"])

point = (10, 20)

squares_loop = []
for number in range(1, 6):
    squares_loop.append(number ** 2)
squares_comprehension = [number ** 2 for number in range(1, 6)]


def print_examples():
    print("1. Чётные числа:", numbers)
    print("2. Товары и цены:")
    for product, price in products.items():
        print(f"{product}: {price} рублей")
    print("3. Множество без повторов: ", tags)
    print("'python' есть во множестве: ", "python" in tags)
    print("4. Координаты: ", point)
    try:
        point[0] = 99
    except TypeError as error:
        print("Кортеж неизменяем: ", error)
    print("5. Квадраты: ", squares_loop)
    print("Квадраты: ", squares_comprehension)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST']) # Маркер для кнопки на роут
def login():
    if request.method == 'GET':
        return render_template('login.html')
    user_login = request.form.get('log_name', '').strip()
    user_password = request.form.get('log_pass', '')
    if db.select_users(user_login, user_password) is not None:
        return "Успешный вход"
    else return render_template('login.html', error='Неверный логин или пароль'

@app.route('/register', methods=['GET', 'POST'])
def register():
        if request.method == 'GET':
            return render_template('register.html')
    email = request.form.get('reg_email', '').strip()
    password = request.form.get('reg_pass', '')

    # Ошибка при отправке пустых полей
    if not email or not password:
        return render_template(
            'register.html',
            error='Заполните поле почты и пароля')
    try:
        db.create_user(email, password)
    except Exception:
            return render_template(
                'register.html',
                error='Пользователь с такой почтой уже зарегистрирован'
            )

    session['user_email'] = email
    return render_template('profile.html', email=email)


if __name__ == '__main__':
    print_examples()
    db = Database('localhost', 'root', 'root', 'academy')
    app.run(host='0.0.0.0', port=15000, debug=True)
