from flask import Flask
from flask_sqlalchemy import flask_sqlalchemy
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__)
    bcrypt.init_app(app)
    db.init_app(app)


    from models.user import User

    with app.app_context():
        db.create_all()

    from routes.auth import auth_bp

    app.register_blueprint(auth_bp, url_prefix="/api")


    @app.get("/")
    def health():
        return {"status": "ok", "service": "Trust Systems API"}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)
