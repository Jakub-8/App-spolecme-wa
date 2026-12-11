from flask import Flask, render_template
from auth import auth_bp
app = Flask(__name__)
from db.db import close_db, init_db

#Registrace Blue Prints
app.register_blueprint(auth_bp)

app.secret_key = "pokemon-tajny-klic-2026"
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

app.teardown_appcontext(close_db)

@app.cli.command("initdb")
def initdb():
    init_db()
    print("Databáze Pokeapp je připravená")

if __name__ == "__main__":
    app.run(debug=True)