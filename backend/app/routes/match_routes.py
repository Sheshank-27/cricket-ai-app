from flask import Blueprint
from models.match import Match

match_bp = Blueprint("matches", __name__)

@match_bp.route("/matches")
def get_matches():

    matches = Match.query.all()

    return [match.to_dict() for match in matches]