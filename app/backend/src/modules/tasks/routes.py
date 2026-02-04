from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from .service import create_task, list_tasks, get_task_by_id


# (IDOR bait ada di /task?id=)

bp = Blueprint("tasks", __name__)

def require_login():
    if "user_id" not in session:
        return False
    return True

@bp.route("/")
def home():
    return redirect(url_for("tasks.list_tasks"))

@bp.route("/tasks")
def list_tasks_route():
    if not require_login():
        return redirect(url_for("auth.login"))
    tasks = list_tasks()
    return render_template("tasks.html", tasks=tasks, user=session.get("username"))

# alias biar clean
list_tasks = list_tasks_route

@bp.route("/tasks/create", methods=["GET", "POST"])
def create():
    if not require_login():
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        body = request.form.get("body", "").strip()
        if not title or not body:
            flash("Title & body required.")
            return redirect(url_for("tasks.create"))

        create_task(session["user_id"], title, body)
        return redirect(url_for("tasks.list_tasks"))

    return render_template("task_detail.html", task=None, mode="create")

@bp.route("/task")
def detail():
    if not require_login():
        return redirect(url_for("auth.login"))

    # WEEK 1: IDOR vulnerability -> no ownership check
    task_id = int(request.args.get("id", "0"))
    task = get_task_by_id(task_id)
    return render_template("task_detail.html", task=task, mode="detail")
