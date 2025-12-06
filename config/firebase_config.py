"""
Firebase configuration and initialization.
"""
import os
from dotenv import load_dotenv
import pyrebase

# Load environment variables
load_dotenv()

# Firebase configuration dictionary
firebase_config = {
    "apiKey": os.getenv("FIREBASE_API_KEY"),
    "authDomain": os.getenv("FIREBASE_AUTH_DOMAIN"),
    "databaseURL": os.getenv("FIREBASE_DATABASE_URL"),
    "projectId": os.getenv("FIREBASE_PROJECT_ID"),
    "storageBucket": os.getenv("FIREBASE_STORAGE_BUCKET"),
    "messagingSenderId": os.getenv("FIREBASE_MESSAGING_SENDER_ID"),
    "appId": os.getenv("FIREBASE_APP_ID"),
}

# Initialize Firebase
firebase = None
auth = None
db = None

def initialize_firebase():
    """Initialize Firebase app and services."""
    global firebase, auth, db
    
    try:
        firebase = pyrebase.initialize_app(firebase_config)
        auth = firebase.auth()
        db = firebase.database()
        print("✓ Firebase initialized successfully")
        return True
    except Exception as e:
        print(f"✗ Firebase initialization failed: {e}")
        return False

def get_auth():
    """Get Firebase Auth instance."""
    if auth is None:
        initialize_firebase()
    return auth

def get_db():
    """Get Firebase Database instance."""
    if db is None:
        initialize_firebase()
    return db
