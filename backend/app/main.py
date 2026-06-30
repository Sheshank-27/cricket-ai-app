from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os
from routes.player_routes import player_bp
from config.database import db
from routes.match_routes import match_bp
from routes.ai_routes import ai_bp

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"postgresql://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


app.register_blueprint(match_bp)
app.register_blueprint(player_bp)
app.register_blueprint(ai_bp)

@app.route("/")
def home():
    return {"message": "Database Connected"}

if __name__ == "__main__":
    app.run(debug=True)
