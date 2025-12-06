"""
Message data model.
"""
from datetime import datetime
from typing import Optional
import uuid


class Message:
    """Message model for chat application."""
    
    def __init__(
        self,
        sender_uid: str,
        sender_username: str,
        text: str,
        conversation_id: str,
        message_id: Optional[str] = None,
        timestamp: Optional[datetime] = None,
        read: bool = False
    ):
        self.message_id = message_id or str(uuid.uuid4())
        self.conversation_id = conversation_id
        self.sender_uid = sender_uid
        self.sender_username = sender_username
        self.text = text
        self.timestamp = timestamp or datetime.now()
        self.read = read
    
    def to_dict(self) -> dict:
        """Convert message object to dictionary for Firebase storage."""
        return {
            "message_id": self.message_id,
            "conversation_id": self.conversation_id,
            "sender_uid": self.sender_uid,
            "sender_username": self.sender_username,
            "text": self.text,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "read": self.read,
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'Message':
        """Create message object from dictionary."""
        return Message(
            message_id=data.get("message_id"),
            conversation_id=data.get("conversation_id", ""),
            sender_uid=data.get("sender_uid", ""),
            sender_username=data.get("sender_username", ""),
            text=data.get("text", ""),
            timestamp=datetime.fromisoformat(data["timestamp"]) if data.get("timestamp") else None,
            read=data.get("read", False),
        )
    
    def __repr__(self) -> str:
        return f"Message(id={self.message_id[:8]}, from={self.sender_username}, text={self.text[:20]}...)"
