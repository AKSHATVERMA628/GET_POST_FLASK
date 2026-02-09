from flask import Flask,redirect, url_for,render_template

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/home')
def hello_home():
    return "<h2>hello from homepage</h2>"

@app.route("/<name>")
def hello_name(name):
    return f'Hello, {name}!'

@app.route('/home/test')
def test_home():
    return render_template("test.html")

if __name__ == '__main__':
    app.run(debug=True)