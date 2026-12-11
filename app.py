import os
import time
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-local-demo-key")

# Read database settings from environment variables.
DB_HOST = os.getenv("DB_HOST", "mysql-db")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "taskuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "task123")
DB_NAME = os.getenv("DB_NAME", "devops_tasks")


def get_connection():
    """Connect to MySQL, retrying while the database is starting."""
    last_error = None
    for attempt in range(1, 16):
        try:
            return mysql.connector.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                connection_timeout=5
            )
        except Error as error:
            last_error = error
            print(f"MySQL not ready (attempt {attempt}/15): {error}")
            time.sleep(2)
    raise last_error


def fetch_tasks():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, task_name, description, status, created_at "
            "FROM tasks ORDER BY id DESC"
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


@app.route("/")
def index():
    try:
        tasks = fetch_tasks()
        return render_template("index.html", tasks=tasks)
    except Error as error:
        app.logger.exception("Could not load tasks")
        return render_template("index.html", tasks=[], db_error=str(error)), 503


@app.route("/add", methods=["POST"])
def add_task():
    task_name = request.form.get("task_name", "").strip()
    description = request.form.get("description", "").strip()

    if not task_name:
        flash("Task title is required.", "error")
        return redirect(url_for("index"))

    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO tasks (task_name, description) VALUES (%s, %s)",
            (task_name, description)
        )
        connection.commit()
        flash("Task added successfully.", "success")
    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            UPDATE tasks
            SET status = CASE
                WHEN status = 'Pending' THEN 'Completed'
                ELSE 'Pending'
            END
            WHERE id = %s
            """,
            (task_id,)
        )
        connection.commit()
        flash("Task status updated.", "success")
    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("index"))


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)

        if request.method == "POST":
            task_name = request.form.get("task_name", "").strip()
            description = request.form.get("description", "").strip()
            status = request.form.get("status", "Pending")

            if not task_name:
                flash("Task title is required.", "error")
                return redirect(url_for("edit_task", task_id=task_id))

            if status not in ("Pending", "Completed"):
                status = "Pending"

            cursor.execute(
                "UPDATE tasks SET task_name=%s, description=%s, status=%s WHERE id=%s",
                (task_name, description, status, task_id)
            )
            connection.commit()
            flash("Task updated successfully.", "success")
            return redirect(url_for("index"))

        cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
        task = cursor.fetchone()
        if task is None:
            flash("Task not found.", "error")
            return redirect(url_for("index"))

        return render_template("edit.html", task=task)
    finally:
        cursor.close()
        connection.close()


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
        connection.commit()
        flash("Task deleted.", "success")
    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    # 0.0.0.0 makes Flask reachable from outside its container.
    app.run(host="0.0.0.0", port=5000, debug=False)
