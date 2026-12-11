from flask import (
    Blueprint,
    render_template,
    request,
    flash
)

from app.security import (
    generate_csrf_token,
    verify_csrf_token
)

from app.validators import (
    validate_username,
    validate_email,
    validate_password,
    validate_password_confirmation,
    normalize_username,
    normalize_email
)

auth_bp = Blueprint("auth", __name__)


@auth_bp.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        # CONTROLLO CSRF

        submitted_token = request.form.get(
            "csrf_token",
            ""
        )

        if not verify_csrf_token(submitted_token):

            flash(
                "Token CSRF non valido.",
                "danger"
            )

            return render_template(
                "register.html",
                csrf_token=generate_csrf_token()
            )

        # USERNAME

        username = request.form.get(
            "username",
            ""
        )

        username = normalize_username(
            username
        )

        is_valid, error_message = (
            validate_username(username)
        )

        if not is_valid:

            flash(
                error_message,
                "danger"
            )

            return render_template(
                "register.html",
                csrf_token=generate_csrf_token(),
                username=username
            )

        # EMAIL

        email = request.form.get(
            "email",
            ""
        )

        email = normalize_email(
            email
        )

        is_valid, error_message = (
            validate_email(email)
        )

        if not is_valid:

            flash(
                error_message,
                "danger"
            )

            return render_template(
                "register.html",
                csrf_token=generate_csrf_token(),
                username=username,
                email=email
            )
        # PASSWORD

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        is_valid, error_message = (
            validate_password(password)
        )

        if not is_valid:

            flash(
                error_message,
                "danger"
            )

            return render_template(
                "register.html",
                csrf_token=generate_csrf_token(),
                username=username,
                email=email
            )

        is_valid, error_message = (
            validate_password_confirmation(
                password,
                confirm_password
            )
        )

        if not is_valid:

            flash(
                error_message,
                "danger"
            )

            return render_template(
                "register.html",
                csrf_token=generate_csrf_token(),
                username=username,
                email=email
            )
        flash(
            "Controllo CSRF superato.",
            "success"
        )

    csrf_token = generate_csrf_token()

    return render_template(
        "register.html",
        csrf_token=csrf_token
    )


@auth_bp.route("/login")
def login():
    return render_template("login.html")