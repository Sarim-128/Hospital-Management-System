from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/appointment')
def appointment():
    return render_template('appointment.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/departments')
def departments():
    return render_template('departments.html')

@app.route('/doctors')
def doctors():
    return render_template('doctors.html')

@app.route('/register')
def register():
    return render_template('register.html')

if __name__=='__main__':
    app.run(debug=True)