from flask import Blueprint, request, jsonify
from models.players import Player
from models.match import Match
from services.bedrock_service import ask_bedrock

ai_bp = Blueprint("ai", __name__)

@ai_bp.route("/ask", methods=["POST"])
def ask():
    data = request.json
    question = data["question"].lower()

    # Show India matches
    if "india" in question and "match" in question:
        matches = Match.query.filter(
            (Match.team1 == "India") | (Match.team2 == "India")
        ).all()

        return jsonify([
            {
                "type": "match",
                "team1": m.team1,
                "team2": m.team2,
                "winner": m.winner,
                "venue": m.venue,
                "score": f"{m.team1_score} - {m.team2_score}"
            }
            for m in matches
        ])

    # Highest run scorer
    elif "most runs" in question or "highest runs" in question:
        player = Player.query.order_by(Player.runs.desc()).first()

        return jsonify({
            "type": "text",
            "answer": f"{player.name} has the highest runs ({player.runs})."
        })

    # Highest average
    elif "highest average" in question:
        player = Player.query.order_by(Player.average.desc()).first()

        return jsonify({
            "type": "text",
            "answer": f"{player.name} has the highest average ({player.average})."
        })

    # Unknown question -> Ask Bedrock
    answer = ask_bedrock(question)
    return jsonify({
        "type": "text",
        "answer": answer
    })