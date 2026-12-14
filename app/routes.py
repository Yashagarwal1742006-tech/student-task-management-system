from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Task

main = Blueprint("main", __name__)

@main.route("/")
def dashboard():
    tasks = Task.query.all()
    return render_template("dashboard.html", tasks=tasks)

@main.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")

    if title:
        task = Task(title=title)
        db.session.add(task)
        db.session.commit()

    return redirect(url_for("main.dashboard"))

@main.route("/delete/<int:task_id>")
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("main.dashboard"))

@main.route("/complete/<int:task_id>")
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.status = "Completed"
    db.session.commit()
    return redirect(url_for("main.dashboard"))
