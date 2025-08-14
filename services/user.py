from app import db
from models.user import User

def create_user(username, password, role, first_name=None, last_name=None, phone_number=None, country_code=None):
    if User.query.filter_by(username=username).first():
        return None, "Username already exists"
    user = User(username=username, role=role, first_name=first_name, last_name=last_name,
                phone_number=phone_number, country_code=country_code)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user, None

def authenticate_user(username, password):
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        return user
    return None