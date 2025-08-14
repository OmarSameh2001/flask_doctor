from datetime import datetime
from app import db, bcrypt
from sqlalchemy.orm import validates

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="patient")
    first_name = db.Column(db.String(120))
    last_name = db.Column(db.String(120))
    phone_number = db.Column(db.String(30), index=True)
    country_code = db.Column(db.String(10), index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password: str):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password: str) -> bool:
        return bcrypt.check_password_hash(self.password_hash, password)

    @validates("role")
    def validate_role(self, key, value):
        assert value in ["patient", "doctor", "admin"]
        return value

    def to_dict(self):
        return {
            "user_id": self.id,
            "username": self.username,
            "role": self.role,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "phone_number": self.phone_number,
            "country_code": self.country_code,
            "created_at": self.created_at.isoformat(),
        }
