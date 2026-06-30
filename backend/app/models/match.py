from config.database import db

class Match(db.Model):

    __tablename__ = "matches"

    id = db.Column(db.Integer, primary_key=True)
    team1 = db.Column(db.String(100))
    team2 = db.Column(db.String(100))
    venue = db.Column(db.String(200))
    match_type = db.Column(db.String(50))
    match_date = db.Column(db.Date)
    team1_score = db.Column(db.Integer)
    team2_score = db.Column(db.Integer)
    winner = db.Column(db.String(100))
    summary = db.Column(db.Text)

    def to_dict(self):
        return {
            "id": self.id,
            "team1": self.team1,
            "team2": self.team2,
            "venue": self.venue,
            "match_type": self.match_type,
            "match_date": str(self.match_date),
            "team1_score": self.team1_score,
            "team2_score": self.team2_score,
            "winner": self.winner,
            "summary": self.summary
        }