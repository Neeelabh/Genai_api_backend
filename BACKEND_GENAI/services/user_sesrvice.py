from typing import Optional, Dict

# services/user_service.py

from models.user import User  # Assuming you have a User model defined
from database import db_session  # Assuming you have a db_session for database operations

class UserService:
    @staticmethod
    def get_user_by_id(user_id: int) -> Optional[User]:
        return db_session.query(User).filter(User.id == user_id).first()

    @staticmethod
    def create_user(user_data: Dict) -> User:
        user = User(**user_data)
        db_session.add(user)
        db_session.commit()
        return user

    @staticmethod
    def update_user(user_id: int, update_data: Dict) -> Optional[User]:
        user = db_session.query(User).filter(User.id == user_id).first()
        if user:
            for key, value in update_data.items():
                setattr(user, key, value)
            db_session.commit()
        return user

    @staticmethod
    def delete_user(user_id: int) -> bool:
        user = db_session.query(User).filter(User.id == user_id).first()
        if user:
            db_session.delete(user)
            db_session.commit()
            return True
        return False