from typing import Dict, Optional
from models import User

class UserManager:
    def __init__(self) -> None:
        self._users: Dict[str, User] = {}

    def add_user(self, user: User) -> None:
        self._users[user.username] = user

    def register_user(self, username: str, quota: int) -> User:
        user = User(username=username, quota=quota)
        self.add_user(user)
        return user

    def get_user(self, username: str) -> Optional[User]:
        return self._users.get(username)

    def has_user(self, username: str) -> bool:
        return username in self._users

    def has_quota(self, username: str) -> bool:
        user = self.get_user(username)
        return user.has_quota() if user else False

    def consume_quota(self, username: str) -> bool:
        user = self.get_user(username)
        return user.consume_quota() if user else False
