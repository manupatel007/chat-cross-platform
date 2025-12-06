"""
Authentication service using Firebase Authentication.
"""
from typing import Optional, Tuple
from config.firebase_config import get_auth, get_db
from models.user import User
from datetime import datetime


class AuthService:
    """Handle user authentication operations."""
    
    def __init__(self):
        self.auth = get_auth()
        self.db = get_db()
    
    def sign_up(self, email: str, password: str, username: str) -> Tuple[bool, Optional[User], Optional[str]]:
        """
        Create a new user account.
        
        Args:
            email: User's email address
            password: User's password
            username: Desired username
            
        Returns:
            Tuple of (success, user_object, error_message)
        """
        try:
            # Check if username is already taken
            if self._is_username_taken(username):
                return False, None, "Username is already taken"
            
            # Create user with Firebase Auth
            user_auth = self.auth.create_user_with_email_and_password(email, password)
            uid = user_auth['localId']
            
            # Create user document in database
            user = User(
                uid=uid,
                email=email,
                username=username,
                created_at=datetime.now(),
                is_online=True
            )
            
            # Save to database
            self.db.child("users").child(uid).set(user.to_dict())
            
            # Also store username mapping for quick lookup
            self.db.child("usernames").child(username).set(uid)
            
            return True, user, None
            
        except Exception as e:
            error_msg = str(e)
            # Parse Firebase error messages
            if "EMAIL_EXISTS" in error_msg:
                return False, None, "Email is already registered"
            elif "WEAK_PASSWORD" in error_msg:
                return False, None, "Password should be at least 6 characters"
            elif "INVALID_EMAIL" in error_msg:
                return False, None, "Invalid email address"
            else:
                return False, None, f"Registration failed: {error_msg}"
    
    def sign_in(self, email: str, password: str) -> Tuple[bool, Optional[User], Optional[str]]:
        """
        Sign in an existing user.
        
        Args:
            email: User's email address
            password: User's password
            
        Returns:
            Tuple of (success, user_object, error_message)
        """
        try:
            # Authenticate with Firebase
            user_auth = self.auth.sign_in_with_email_and_password(email, password)
            uid = user_auth['localId']
            
            # Get user data from database
            user_data = self.db.child("users").child(uid).get().val()
            
            if not user_data:
                return False, None, "User data not found"
            
            user = User.from_dict(user_data)
            
            # Update online status
            self.db.child("users").child(uid).update({
                "is_online": True,
                "last_seen": datetime.now().isoformat()
            })
            
            return True, user, None
            
        except Exception as e:
            error_msg = str(e)
            if "INVALID_PASSWORD" in error_msg or "EMAIL_NOT_FOUND" in error_msg:
                return False, None, "Invalid email or password"
            elif "INVALID_EMAIL" in error_msg:
                return False, None, "Invalid email address"
            else:
                return False, None, f"Login failed: {error_msg}"
    
    def sign_out(self, uid: str) -> bool:
        """
        Sign out the current user.
        
        Args:
            uid: User ID
            
        Returns:
            Success status
        """
        try:
            # Update online status
            self.db.child("users").child(uid).update({
                "is_online": False,
                "last_seen": datetime.now().isoformat()
            })
            return True
        except Exception as e:
            print(f"Sign out error: {e}")
            return False
    
    def get_user(self, uid: str) -> Optional[User]:
        """
        Get user by UID.
        
        Args:
            uid: User ID
            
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
    
    def _is_username_taken(self, username: str) -> bool:
        """
        Check if username is already taken.
        
        Args:
            username: Username to check
            
        Returns:
            True if taken, False otherwise
        """
        try:
            result = self.db.child("usernames").child(username).get().val()
            return result is not None
        except Exception as e:
            print(f"Error checking username: {e}")
            return False
