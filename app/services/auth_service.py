from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import  verify_password


def get_user_by_username(db: Session, name: str):
    return db.query(User).filter(User.name == name).first()

# AUTH
def authenticate_user(db: Session, name: str, password: str):
    user = get_user_by_username(db, name)

    if not user:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    return user