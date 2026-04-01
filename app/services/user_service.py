from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password, verify_password


# CREATE USER
def create_user(db: Session, user: UserCreate):
    db_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# READ
def get_users(db: Session):
    return db.query(User).all()


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def get_user_by_username(db: Session, name: str):
    return db.query(User).filter(User.name == name).first()

# UPDATE
def update_user(db: Session, user_id: int, data: UserUpdate):
    user = get_user(db, user_id)

    if not user:
        return None

    if data.name is not None:
        user.name = data.name

    if data.email is not None:
        user.email = data.email

    if data.password is not None:
        user.hashed_password = hash_password(data.password)

    db.commit()
    db.refresh(user)
    return user


# DELETE
def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)

    if not user:
        return None

    db.delete(user)
    db.commit()
    return user

