# login  and signup
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_pymongo import PyMongo
from werkzeug.security import generate_password_hash, check_password_hash

# Initialize Flask app
app = Flask(_name_, template_folder="templates")
app.config["SECRET_KEY"] = "df69027cc0d1f63aef656879bc56fa0c6b1012167877c7c68ff0f8bbeba317b1"

# MongoDB Configuration
app.config["MONGO_URI"] = "mongodb://localhost:27017/userdatabase"
mongo = PyMongo(app)

# Route for Signup
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        print(request.form)  # Debugging: Check what data is being sent
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()  # Use .get() to avoid KeyError

        if not password:  # Check if password is missing
            flash("Password is required!", "danger")
            return redirect(url_for("signup"))

        if mongo.db.users.find_one({"email": email}):
            flash("Email already exists! Try logging in.", "danger")
            return redirect(url_for("signup"))

        hashed_password = generate_password_hash(password)
        mongo.db.users.insert_one({"name": name, "email": email, "password": hashed_password})

        flash("Signup successful! Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("signup.html")


# Route for Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        print(request.form)  # Debugging: Check received form data
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        if not password:  # Check if password is missing
            flash("Password is required!", "danger")
            return redirect(url_for("login"))

        user = mongo.db.users.find_one({"email": email})

        if user and check_password_hash(user["password"], password):
            flash(f"Welcome {user['name']}!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid email or password!", "danger")

    return render_template("login.html")


@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

if _name_ == "_main_":
    app.run(debug=True)