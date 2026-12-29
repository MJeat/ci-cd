from flask import Flask
from app import add

server = Flask(__name__)


@server.route("/")
def home():
    return f"Hello from Render! 2 + 3 = {add(2, 3)}"
