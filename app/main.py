from flask import Blueprint, jsonify


main = Blueprint("main", __name__)


@main.route("/")
def home():
    return jsonify({
        "message": "DevOps Status API is running!"
    })


@main.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })
