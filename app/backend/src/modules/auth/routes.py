from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from .service import create_user, verify_user

bp = Blueprint("auth", __name__)

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            flash("Username & password required.")
            return render_template("register.html")

        try:
            create_user(username, password)
        except Exception:
            # WEEK 1: error handling minimal (bisa bocor detail nanti)
            flash("Register failed (maybe username already exists).")
            return render_template("register.html")

        flash("Registered! Please login.")
        return redirect(url_for("auth.login"))

    return render_template("register.html")

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        user = verify_user(username, password)
        if not user:
            flash("Invalid credentials.")
            return render_template("login.html")

        # WEEK 1: session basic
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return redirect(url_for("tasks.list_tasks"))

    return render_template("login.html")

@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
