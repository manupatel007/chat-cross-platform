# ChatApp - Cross-Platform Chat Application

A simple, cross-platform chat application built with Flet (Python) and Firebase.

## Features

- 🔐 Simple email/password authentication
- 💬 Real-time messaging
- 📱 Cross-platform support (Web, Android, Windows)
- 🔔 Push notifications
- 🎨 Modern, clean UI

## Tech Stack

- **Frontend**: Flet (Python)
- **Backend**: Firebase (Authentication, Firestore, Cloud Messaging)
- **Language**: Python 3.8+

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- A Firebase project (see Firebase Setup below)

### 2. Installation

```bash
# Clone or navigate to the project directory
cd chat-app-flet

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Firebase Setup

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or select an existing one
3. Enable **Authentication** with Email/Password provider
4. Create a **Firestore Database** (start in test mode for development)
5. Enable **Cloud Messaging** (for push notifications)
6. Get your Firebase configuration:
   - Go to Project Settings > General
   - Scroll to "Your apps" and click on Web app (</> icon)
   - Copy the configuration values

7. Create a `.env` file in the project root:
   ```bash
   cp .env.example .env
   ```

8. Fill in your Firebase credentials in the `.env` file

### 4. Running the App

```bash
# Run for development
python main.py

# Run for web
flet run main.py --web

# Run for Android (requires Android SDK)
flet build apk

# Run for Windows
flet build windows
```

## Project Structure

```
chat-app-flet/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not in git)
├── .env.example           # Environment template
├── config/
│   ├── firebase_config.py  # Firebase initialization
│   └── app_config.py       # App settings
├── services/
│   ├── auth_service.py     # Authentication logic
│   ├── chat_service.py     # Messaging logic
│   └── notification_service.py  # Push notifications
├── ui/
│   ├── login_view.py       # Login screen
│   ├── register_view.py    # Registration screen
│   ├── chat_list_view.py   # Conversations list
│   └── chat_view.py        # Chat interface
├── models/
│   ├── user.py             # User data model
│   └── message.py          # Message data model
└── assets/
    └── icon.png            # App icon
```

## Development Status

- [x] Project setup
- [ ] Authentication system
- [ ] Chat UI
- [ ] Real-time messaging
- [ ] Push notifications

## License

MIT
