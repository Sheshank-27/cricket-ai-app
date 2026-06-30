from config.database import db

class Player(db.Model):
    __tablename__ = "players"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    team = db.Column(db.String(100))
    matches = db.Column(db.Integer)
    runs = db.Column(db.Integer)
    average = db.Column(db.Float)
    strike_rate = db.Column(db.Float)
    highest_score = db.Column(db.Integer)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "team": self.team,
            "matches": self.matches,
            "runs": self.runs,
            "average": self.average,
            "strike_rate": self.strike_rate,
            "highest_score": self.highest_score
        }