# Firebase Setup Guide

Follow these steps to set up Firebase for your ChatApp.

## Step 1: Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click **"Add project"** or select an existing project
3. Enter a project name (e.g., "ChatApp")
4. Click **Continue**
5. (Optional) Enable Google Analytics
6. Click **Create project**
7. Wait for project creation to complete

## Step 2: Enable Authentication

1. In your Firebase project, click **"Authentication"** in the left sidebar
2. Click **"Get started"**
3. Go to the **"Sign-in method"** tab
4. Click on **"Email/Password"**
5. Toggle **"Enable"** to ON
6. Click **"Save"**

## Step 3: Create Firestore Database

1. Click **"Firestore Database"** in the left sidebar
2. Click **"Create database"**
3. Select **"Start in test mode"** (for development)
   - For production, you'll need to set up security rules
4. Choose a location (select closest to your users)
5. Click **"Enable"**

## Step 4: Enable Cloud Messaging

1. Click **"Cloud Messaging"** in the left sidebar (under "Engage")
2. Cloud Messaging is automatically enabled for your project
3. You'll configure this later for push notifications

## Step 5: Get Firebase Configuration

### For Web App

1. Go to **Project Settings** (gear icon in left sidebar)
2. Scroll down to **"Your apps"** section
3. Click the **Web icon** (</>)
4. Register your app:
   - App nickname: "ChatApp Web"
   - **Do NOT** check "Set up Firebase Hosting"
   - Click **"Register app"**
5. Copy the Firebase configuration object that looks like this:

```javascript
const firebaseConfig = {
  apiKey: "AIza...",
  authDomain: "your-project.firebaseapp.com",
  databaseURL: "https://your-project.firebaseio.com",
  projectId: "your-project-id",
  storageBucket: "your-project.appspot.com",
  messagingSenderId: "123456789",
  appId: "1:123456789:web:abc123..."
};
```

6. Click **"Continue to console"**

## Step 6: Configure Your App

1. In your project folder, copy the `.env.example` file:
   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file and fill in the values from Firebase config:

```env
FIREBASE_API_KEY=AIza...
FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
FIREBASE_DATABASE_URL=https://your-project.firebaseio.com
FIREBASE_PROJECT_ID=your-project-id
FIREBASE_STORAGE_BUCKET=your-project.appspot.com
FIREBASE_MESSAGING_SENDER_ID=123456789
FIREBASE_APP_ID=1:123456789:web:abc123...
FIREBASE_WEB_API_KEY=AIza...
```

> **Note**: `FIREBASE_WEB_API_KEY` is the same as `FIREBASE_API_KEY`

## Step 7: Set Up Firestore Security Rules (Important!)

For development, you can use test mode rules, but for production, you should set proper security rules.

1. Go to **Firestore Database** > **Rules** tab
2. Replace the rules with:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Users can read/write their own user document
    match /users/{userId} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && request.auth.uid == userId;
    }
    
    // Users can read conversations they're part of
    match /conversations/{conversationId} {
      allow read: if request.auth != null && 
        request.auth.uid in resource.data.participants;
      allow create: if request.auth != null;
      
      // Messages within conversations
      match /messages/{messageId} {
        allow read: if request.auth != null && 
          request.auth.uid in get(/databases/$(database)/documents/conversations/$(conversationId)).data.participants;
        allow create: if request.auth != null && 
          request.auth.uid in get(/databases/$(database)/documents/conversations/$(conversationId)).data.participants;
      }
    }
  }
}
```

3. Click **"Publish"**

## Step 8: Firestore Database Structure

Your app will automatically create the following structure:

```
/users/{userId}
  - uid: string
  - email: string
  - username: string
  - created_at: timestamp
  - fcm_token: string (for notifications)
  - is_online: boolean
  - last_seen: timestamp

/conversations/{conversationId}
  - conversation_id: string
  - participants: array of user IDs
  - created_at: timestamp
  - last_message: string
  - last_message_timestamp: timestamp
  
  /messages/{messageId}
    - message_id: string
    - sender_uid: string
    - sender_username: string
    - text: string
    - timestamp: timestamp
    - read: boolean
```

## Verification

To verify your setup is correct:

1. Make sure your `.env` file has all the required values
2. Run the app: `python main.py`
3. If Firebase is configured correctly, you should see:
   - `✓ Firebase initialized successfully`
4. If you see an error, check:
   - All values in `.env` are correct
   - No extra quotes or spaces in values
   - Firebase project has Authentication and Firestore enabled

## Troubleshooting

### "Firebase initialization failed"
- Check that all values in `.env` are correct
- Ensure there are no quotes around the values
- Verify the project exists in Firebase Console

### "Authentication failed"
- Make sure Email/Password provider is enabled in Firebase Console
- Check that your `.env` file has the correct API key

### "Permission denied" errors
- Review Firestore security rules
- Make sure the user is authenticated before accessing data
- Check that the user has permission to access the data

## Next Steps

Once Firebase is set up, you can:
1. Run the app and test authentication
2. Create user accounts
3. Send messages between users
4. Enable push notifications (requires additional mobile setup)

## Additional Resources

- [Firebase Documentation](https://firebase.google.com/docs)
- [Firestore Security Rules](https://firebase.google.com/docs/firestore/security/get-started)
- [Firebase Authentication](https://firebase.google.com/docs/auth)
