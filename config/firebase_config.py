import os
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials, auth, db

# Load environment variables
load_dotenv()

# Firebase configuration dictionary (kept for reference and API keys)
firebase_config = {
    "apiKey": os.getenv("FIREBASE_API_KEY"),
    "authDomain": os.getenv("FIREBASE_AUTH_DOMAIN"),
    "databaseURL": os.getenv("FIREBASE_DATABASE_URL"),
    "projectId": os.getenv("FIREBASE_PROJECT_ID"),
    "storageBucket": os.getenv("FIREBASE_STORAGE_BUCKET"),
    "messagingSenderId": os.getenv("FIREBASE_MESSAGING_SENDER_ID"),
    "appId": os.getenv("FIREBASE_APP_ID"),
}

def initialize_firebase():
    """Initialize Firebase app and services."""
    try:
        if not firebase_config["databaseURL"]:
             print("! Missing FIREBASE_DATABASE_URL in environment")
             return False

        if not firebase_admin._apps:
            service_account_path = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")
            
            if service_account_path and os.path.exists(service_account_path):
                cred = credentials.Certificate(service_account_path)
                firebase_admin.initialize_app(cred, {
                    'databaseURL': firebase_config['databaseURL']
                })
                print("✓ Firebase initialized successfully (Service Account)")
            else:
                # Fallback for environments where default credentials might work
                print("! No service account found. Attempting default initialization.")
                firebase_admin.initialize_app(options={
                    'databaseURL': firebase_config['databaseURL']
                })
                print("✓ Firebase initialized successfully (Default/No Creds)")

        return True
    except Exception as e:
        print(f"✗ Firebase initialization failed: {e}")
        return False

def get_auth():
    """Get Firebase Auth module (Admin SDK)."""
    # Note: This is the Admin Auth, not client auth.
    if not firebase_admin._apps:
        initialize_firebase()
    return auth

def get_db():
    """Get Firebase Database reference."""
    if not firebase_admin._apps:
        initialize_firebase()
    return db.reference()
