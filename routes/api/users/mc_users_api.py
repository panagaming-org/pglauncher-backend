from flask import jsonify, Blueprint, request
import service.mc_user_service as mc_user_service

mc_users_api = Blueprint("users_api", __name__)

@mc_users_api.get("/registered/<string:username>")
def user_registered(username):
    if mc_user_service.user_registered(username):
        return jsonify({"registered": True}), 200
    return jsonify({"registered": False}), 200