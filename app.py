from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def main():
    return render_template('main.html')

@app.route("/delete")
def detele():
    pass

@app.route("/login")
def login():
    return render_template('login.html')

@app.route("/register")
def register():
    return render_template('register.html')