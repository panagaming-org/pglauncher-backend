from flask import Flask, jsonify, Blueprint

main_api = Blueprint("main_api", __name__)

@main_api.route("/")
def index():
    return jsonify({"message": "BackEnd del launcher de PanaGaming"}), 200

@main_api.get("/health")
def health():
    return jsonify({"health": True})