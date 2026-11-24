from flask import Blueprint

auth = Blueprint("auth", __name__)


@auth.route("/register")
def register():
    return "Register"



@auth.route("/login")
def login():
    return "Login"