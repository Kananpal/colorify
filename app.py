from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from PIL import Image, ImageEnhance
import os
from colorize import colorize_image


app = Flask(__name__)


UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


OUTPUT_FOLDER = os.path.join(app.root_path, 'static', 'outputs')

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    email = db.Column(db.String(100))
    password = db.Column(db.String(100))


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        new_user = User(
            username=username,
            email=email,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect('/login')

    return render_template("signup.html")


@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:
            return redirect('/dashboard')

        return "Wrong email or password"

    return render_template("login.html")


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    if request.method == 'POST':

        file = request.files['image']

        if file:

            filepath = os.path.join(
                app.config['UPLOAD_FOLDER'],
                file.filename
            )

            file.save(filepath)

            output_name = "colorized_" + file.filename

            output_path = os.path.join(
                app.config['OUTPUT_FOLDER'],
                output_name
            )

            colorize_image(filepath, output_path)

            return render_template(
                "dashboard.html",
                image=file.filename,
                output=output_name
            )

    return render_template("dashboard.html")


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)