"""
User data model.
"""
from datetime import datetime
from typing import Optional


class User:
    """User model for chat application."""
    
    def __init__(
        self,
        uid: str,
        email: str,
        username: str,
        created_at: Optional[datetime] = None,
        fcm_token: Optional[str] = None,
        is_online: bool = False,
        last_seen: Optional[datetime] = None
    ):
        self.uid = uid
        self.email = email
        self.username = username
        self.created_at = created_at or datetime.now()
        self.fcm_token = fcm_token
        self.is_online = is_online
        self.last_seen = last_seen or datetime.now()
    
    def to_dict(self) -> dict:
        """Convert user object to dictionary for Firebase storage."""
        return {
            "uid": self.uid,
            "email": self.email,
            "username": self.username,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "fcm_token": self.fcm_token,
            "is_online": self.is_online,
            "last_seen": self.last_seen.isoformat() if self.last_seen else None,
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'User':
        """Create user object from dictionary."""
        return User(
            uid=data.get("uid", ""),
            email=data.get("email", ""),
            username=data.get("username", ""),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else None,
            fcm_token=data.get("fcm_token"),
            is_online=data.get("is_online", False),
            last_seen=datetime.fromisoformat(data["last_seen"]) if data.get("last_seen") else None,
        )
    
    def __repr__(self) -> str:
        return f"User(uid={self.uid}, email={self.email}, username={self.username})"
