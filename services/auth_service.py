"""
Authentication service using Firebase Authentication.
"""
import os
import requests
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
            
            # Create user with Firebase Auth (Admin SDK)
            try:
                user_record = self.auth.create_user(
                    email=email,
                    password=password,
                    display_name=username
                )
                uid = user_record.uid
            except ValueError as ve:
                return False, None, str(ve)
            except Exception as e:
                # Map common firebase exceptions if possible, otherwise use string
                error_msg = str(e)
                if "EMAIL_EXISTS" in error_msg:
                    return False, None, "Email is already registered"
                elif "WEAK_PASSWORD" in error_msg:
                    return False, None, "Password should be at least 6 characters"
                elif "INVALID_EMAIL" in error_msg:
                    return False, None, "Invalid email address"
                return False, None, f"Registration failed: {error_msg}"
            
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
            return False, None, f"Registration system error: {str(e)}"
    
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
            # Authenticate with Firebase REST API
            api_key = os.getenv("FIREBASE_API_KEY")
            if not api_key:
                return False, None, "Firebase API Key not configured"

            url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={api_key}"
            payload = {
                "email": email,
                "password": password,
                "returnSecureToken": True
            }
            
            response = requests.post(url, json=payload)
            response_data = response.json()
            
            if response.status_code != 200:
                error_msg = response_data.get("error", {}).get("message", "Unknown error")
                if "INVALID_PASSWORD" in error_msg or "EMAIL_NOT_FOUND" in error_msg:
                    return False, None, "Invalid email or password"
                elif "INVALID_EMAIL" in error_msg:
                    return False, None, "Invalid email address"
                else:
                    return False, None, f"Login failed: {error_msg}"

            uid = response_data.get("localId")
            
            # Get user data from database
            user_data = self.db.child("users").child(uid).get()
            
            if not user_data:
                # Fallback if user exists in Auth but not in DB (shouldn't happen in normal flow)
                return False, None, "User data not found in database"
            
            user = User.from_dict(user_data)
            
            # Update online status
            self.db.child("users").child(uid).update({
                "is_online": True,
                "last_seen": datetime.now().isoformat()
            })
            
            return True, user, None
            
        except Exception as e:
            return False, None, f"Login system error: {str(e)}"
    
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
            user_data = self.db.child("users").child(uid).get()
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
            result = self.db.child("usernames").child(username).get()
            return result is not None
        except Exception as e:
            print(f"Error checking username: {e}")
            return False
