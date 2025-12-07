"""
Chat service for managing conversations and messages.
"""
from typing import List, Optional, Callable
from config.firebase_config import get_db
from models.message import Message
from models.user import User
from datetime import datetime
import uuid


class ChatService:
    """Handle chat and messaging operations."""
    
    def __init__(self):
        self.db = get_db()
    
    def create_conversation(self, user1_uid: str, user2_uid: str) -> str:
        """
        Create a new conversation between two users.
        
        Args:
            user1_uid: First user's UID
            user2_uid: Second user's UID
            
        Returns:
            Conversation ID
        """
        # Create a consistent conversation ID based on sorted UIDs
        sorted_uids = sorted([user1_uid, user2_uid])
        conversation_id = f"{sorted_uids[0]}_{sorted_uids[1]}"
        
        # Check if conversation already exists
        existing = self.db.child("conversations").child(conversation_id).get().val()
        if existing:
            return conversation_id
        
        # Create new conversation
        conversation_data = {
            "conversation_id": conversation_id,
            "participants": [user1_uid, user2_uid],
            "created_at": datetime.now().isoformat(),
            "last_message": "",
            "last_message_timestamp": datetime.now().isoformat(),
        }
        
        self.db.child("conversations").child(conversation_id).set(conversation_data)
        return conversation_id
    
    def send_message(self, conversation_id: str, sender_uid: str, sender_username: str, text: str) -> bool:
        """
        Send a message in a conversation.
        
        Args:
            conversation_id: Conversation ID
            sender_uid: Sender's UID
            sender_username: Sender's username
            text: Message text
            
        Returns:
            Success status
        """
        try:
            message = Message(
                conversation_id=conversation_id,
                sender_uid=sender_uid,
                sender_username=sender_username,
                text=text,
            )
            
            # Save message
            self.db.child("conversations").child(conversation_id).child("messages").child(message.message_id).set(message.to_dict())
            
            # Update conversation's last message
            self.db.child("conversations").child(conversation_id).update({
                "last_message": text,
                "last_message_timestamp": message.timestamp.isoformat(),
            })
            
            return True
        except Exception as e:
            print(f"Error sending message: {e}")
            return False
    
    def get_messages(self, conversation_id: str, limit: int = 50) -> List[Message]:
        """
        Get messages from a conversation.
        
        Args:
            conversation_id: Conversation ID
            limit: Maximum number of messages to retrieve
            
        Returns:
            List of messages
        """
        try:
            messages_data = self.db.child("conversations").child(conversation_id).child("messages").get().val()
            
            if not messages_data:
                return []
            
            messages = []
            for msg_id, msg_data in messages_data.items():
                messages.append(Message.from_dict(msg_data))
            
            # Sort by timestamp
            messages.sort(key=lambda m: m.timestamp)
            
            # Return last N messages
            return messages[-limit:]
        except Exception as e:
            print(f"Error getting messages: {e}")
            return []
    
    def get_user_conversations(self, user_uid: str) -> List[dict]:
        """
        Get all conversations for a user.
        
        Args:
            user_uid: User's UID
            
        Returns:
            List of conversation data
        """
        try:
            all_conversations = self.db.child("conversations").get().val()
            
            if not all_conversations:
                return []
            
            user_conversations = []
            for conv_id, conv_data in all_conversations.items():
                if user_uid in conv_data.get("participants", []):
                    user_conversations.append(conv_data)
            
            # Sort by last message timestamp
            user_conversations.sort(
                key=lambda c: c.get("last_message_timestamp", ""),
                reverse=True
            )
            
            return user_conversations
        except Exception as e:
            print(f"Error getting conversations: {e}")
            return []
    
    def get_other_user_in_conversation(self, conversation_id: str, current_user_uid: str) -> Optional[str]:
        """
        Get the other user's UID in a conversation.
        
        Args:
            conversation_id: Conversation ID
            current_user_uid: Current user's UID
            
        Returns:
            Other user's UID or None
        """
        try:
            conv_data = self.db.child("conversations").child(conversation_id).get().val()
            if not conv_data:
                return None
            
            participants = conv_data.get("participants", [])
            for uid in participants:
                if uid != current_user_uid:
                    return uid
            return None
        except Exception as e:
            print(f"Error getting other user: {e}")
            return None
    
    def get_user_by_uid(self, uid: str) -> Optional[User]:
        """
        Get user data by UID.
        
        Args:
            uid: User's UID
            
        Returns:
            User object or None
        """
        try:
            user_data = self.db.child("users").child(uid).get().val()
            if user_data:
                return User.from_dict(user_data)
            return None
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    def search_users(self, query: str, exclude_uid: str = None) -> List[User]:
        """
        Search for users by username or email.
        
        Args:
            query: Search query
            exclude_uid: UID to exclude from results
            
        Returns:
            List of users matching query
        """
        try:
            all_users = self.db.child("users").get().val()
            
            if not all_users:
                return []
            
            results = []
            query_lower = query.lower()
            
            for uid, user_data in all_users.items():
                if exclude_uid and uid == exclude_uid:
                    continue
                
                username = user_data.get("username", "").lower()
                email = user_data.get("email", "").lower()
                
                if query_lower in username or query_lower in email:
                    results.append(User.from_dict(user_data))
            
            return results
        except Exception as e:
            print(f"Error searching users: {e}")
            return []
    
    def listen_to_messages(self, conversation_id: str, callback: Callable):
        """
        Set up a listener for new messages in a conversation.
        
        Args:
            conversation_id: Conversation ID
            callback: Function to call when messages change
        """
        # Note: Real-time listeners require firebase-admin or different approach
        # For now, this is a placeholder for polling-based updates
        pass
