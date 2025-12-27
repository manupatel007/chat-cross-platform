import os
import uuid
import time
from services.auth_service import AuthService
from services.chat_service import ChatService
from config.firebase_config import initialize_firebase, get_db

def test_services():
    print("--- Starting Verification ---")
    
    # 1. Initialize
    if not initialize_firebase():
        print("✗ Failed to initialize Firebase (Check .env configuration)")
        print("Skipping further verification steps.")
        return
    
    print("✓ Firebase initialized")
    
    auth_service = AuthService()
    chat_service = ChatService()
    
    # Generate random test user
    random_id = str(uuid.uuid4())[:8]
    email = f"test_{random_id}@example.com"
    password = "password123"
    username = f"user_{random_id}"
    
    print(f"Creating user: {email} / {username}")
    
    # 2. Sign Up
    success, user, error = auth_service.sign_up(email, password, username)
    if not success:
        print(f"✗ Sign up failed: {error}")
        return
    print(f"✓ Sign up successful: {user.uid}")
    
    # 3. Sign In
    success, signed_in_user, error = auth_service.sign_in(email, password)
    if not success:
        print(f"✗ Sign in failed: {error}")
        return
    print(f"✓ Sign in successful")
    
    # 4. Create Conversation (with self for simplicity, or mock another user)
    # Let's create another user to have a real conversation
    random_id2 = str(uuid.uuid4())[:8]
    email2 = f"test_{random_id2}@example.com"
    username2 = f"user_{random_id2}"
    success, user2, _ = auth_service.sign_up(email2, password, username2)
    if not success:
        print("✗ Failed to create second user")
        return
        
    print(f"✓ Created second user: {user2.uid}")
    
    # Create conversation
    conv_id = chat_service.create_conversation(user.uid, user2.uid)
    print(f"✓ Conversation created: {conv_id}")
    
    # 5. Send Message
    msg_text = f"Hello from {username}"
    success = chat_service.send_message(conv_id, user.uid, username, msg_text)
    if not success:
        print("✗ Failed to send message")
        return
    print("✓ Message sent")
    
    # 6. Get Messages
    messages = chat_service.get_messages(conv_id)
    if len(messages) > 0 and messages[0].text == msg_text:
        print(f"✓ Messages retrieved: {len(messages)} found")
    else:
        print(f"✗ Failed to retrieve messages or mismatch. Found: {len(messages)}")
        
    print("--- Verification Complete ---")

if __name__ == "__main__":
    try:
        test_services()
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
