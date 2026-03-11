from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"


def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


# ---------------- HOME / DASHBOARD ----------------

@app.route("/")
def home():

    if "user_id" not in session:
        return redirect("/login")

    user_id = session["user_id"]

    conn = get_db()

    tasks = conn.execute(
        "SELECT * FROM tasks WHERE user_id=?",
        (user_id,)
    ).fetchall()

    conn.close()

    return render_template("dashboard.html", tasks=tasks)


# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()

        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()

        conn.close()

        if user:
            session["user"] = user["username"]
            session["user_id"] = user["id"]
            return redirect("/")
        else:
            return "Invalid Login"

    return render_template("login.html")


# ---------------- REGISTER ----------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()

        conn.execute(
            "INSERT INTO users (username,password) VALUES (?,?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")


# ---------------- LOGOUT ----------------

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ---------------- ADD TASK ----------------

@app.route("/add", methods=["POST"])
def add():

    if "user_id" not in session:
        return redirect("/login")

    task = request.form["task"]
    priority = request.form["priority"]
    user_id = session["user_id"]

    conn = get_db()

    conn.execute(
        "INSERT INTO tasks (user_id,task,priority,status) VALUES (?,?,?,?)",
        (user_id, task, priority, "Pending")
    )

    conn.commit()
    conn.close()

    return redirect("/")


# ---------------- DELETE TASK ----------------

@app.route("/delete/<int:id>")
def delete(id):

    if "user_id" not in session:
        return redirect("/login")

    user_id = session["user_id"]

    conn = get_db()

    conn.execute(
        "DELETE FROM tasks WHERE id=? AND user_id=?",
        (id, user_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# ---------------- COMPLETE TASK ----------------

@app.route("/complete/<int:id>")
def complete(id):

    if "user_id" not in session:
        return redirect("/login")

    user_id = session["user_id"]

    conn = get_db()

    conn.execute(
        "UPDATE tasks SET status='Completed' WHERE id=? AND user_id=?",
        (id, user_id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# ---------------- EDIT TASK ----------------

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    if "user_id" not in session:
        return redirect("/login")

    user_id = session["user_id"]

    conn = get_db()

    if request.method == "POST":

        task = request.form["task"]
        priority = request.form["priority"]

        conn.execute(
            "UPDATE tasks SET task=?,priority=? WHERE id=? AND user_id=?",
            (task, priority, id, user_id)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    task = conn.execute(
        "SELECT * FROM tasks WHERE id=? AND user_id=?",
        (id, user_id)
    ).fetchone()

    conn.close()

    return render_template("edit_task.html", task=task)


# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    app.run(debug=True)