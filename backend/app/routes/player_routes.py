from flask import Blueprint
from models.players import Player

player_bp = Blueprint("players", __name__)

@player_bp.route("/players")
def get_players():

    players = Player.query.all()

    return [player.to_dict() for player in players]