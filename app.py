from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    message = ''
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        school = request.form.get('school')
        print(f"New Registration: {name}, Age: {age}, School: {school}")
        message = f"Thanks {name}! You are registered successfully."
    return render_template('register.html', message=message)

if __name__ == "__main__":
    app.run(debug=True)
