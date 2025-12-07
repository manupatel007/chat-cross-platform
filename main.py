"""
ChatApp - Cross-Platform Chat Application
Main entry point for the application.
"""
import flet as ft
from config.firebase_config import initialize_firebase
from config.app_config import (
    APP_NAME,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_MIN_WIDTH,
    WINDOW_MIN_HEIGHT,
)
from services.auth_service import AuthService
from services.chat_service import ChatService
from ui.login_view import LoginView
from ui.register_view import RegisterView
from ui.chat_list_view import ChatListView
from ui.chat_view import ChatView


class ChatApp:
    """Main application class."""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_user = None
        self.auth_service = AuthService()
        self.chat_service = ChatService()
        
        # Views
        self.login_view = None
        self.register_view = None
        self.chat_list_view = None
        self.chat_view = None
        
        # Current conversation
        self.current_conversation_id = None
        self.current_other_user = None
        
        self.setup_page()
        self.show_login()
    
    def setup_page(self):
        """Configure page settings."""
        self.page.title = APP_NAME
        self.page.window_width = WINDOW_WIDTH
        self.page.window_height = WINDOW_HEIGHT
        self.page.window_min_width = WINDOW_MIN_WIDTH
        self.page.window_min_height = WINDOW_MIN_HEIGHT
        self.page.padding = 0
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.scroll = ft.ScrollMode.AUTO
    
    def show_login(self):
        """Show login screen."""
        self.page.clean()
        self.login_view = LoginView(
            page=self.page,
            on_login=self.handle_login,
            on_register_click=self.show_register
        )
        self.page.add(self.login_view.container)
        self.page.update()
    
    def show_register(self):
        """Show registration screen."""
        self.page.clean()
        self.register_view = RegisterView(
            page=self.page,
            on_register=self.handle_register,
            on_login_click=self.show_login
        )
        self.page.add(self.register_view.container)
        self.page.update()
    
    def handle_login(self, email: str, password: str):
        """Handle user login."""
        success, user, error = self.auth_service.sign_in(email, password)
        
        if success:
            self.current_user = user
            print(f"✓ Login successful: {user.username}")
            self.login_view.clear_fields()
            self.show_chat_list()
        else:
            self.login_view.show_error(error)
    
    def handle_register(self, email: str, password: str, username: str):
        """Handle user registration."""
        success, user, error = self.auth_service.sign_up(email, password, username)
        
        if success:
            self.current_user = user
            print(f"✓ Registration successful: {user.username}")
            self.register_view.show_success("Account created successfully!")
            # Wait a moment then show chat list
            self.page.run_task(self.delayed_show_chat_list)
        else:
            self.register_view.show_error(error)
    
    async def delayed_show_chat_list(self):
        """Show chat list after a short delay."""
        import asyncio
        await asyncio.sleep(1)
        self.show_chat_list()
    
    def show_chat_list(self):
        """Show chat list screen."""
        self.page.clean()
        self.chat_list_view = ChatListView(
            page=self.page,
            current_user=self.current_user,
            on_chat_click=self.open_chat,
            on_logout=self.handle_logout,
            on_search_user=self.handle_search_users,
        )
        self.page.add(self.chat_list_view.container)
        
        # Load conversations
        self.refresh_conversations()
        self.page.update()
    
    def refresh_conversations(self):
        """Refresh the conversations list."""
        if not self.current_user or not self.chat_list_view:
            return
        
        conversations = self.chat_service.get_user_conversations(self.current_user.uid)
        self.chat_list_view.update_conversations(conversations, self.chat_service)
    
    def handle_search_users(self, query: str):
        """Handle user search."""
        users = self.chat_service.search_users(query, exclude_uid=self.current_user.uid)
        self.chat_list_view.show_search_results(users)
    
    def open_chat(self, other_user_uid: str):
        """Open chat with a specific user."""
        # Get other user's info
        other_user = self.chat_service.get_user_by_uid(other_user_uid)
        if not other_user:
            print("User not found")
            return
        
        # Create or get conversation
        conversation_id = self.chat_service.create_conversation(
            self.current_user.uid,
            other_user_uid
        )
        
        self.current_conversation_id = conversation_id
        self.current_other_user = other_user
        
        # Show chat view
        self.show_chat(conversation_id)
    
    def show_chat(self, conversation_id: str):
        """Show individual chat screen."""
        self.page.clean()
        self.chat_view = ChatView(
            page=self.page,
            current_user=self.current_user,
            other_user=self.current_other_user,
            on_back=self.back_to_chat_list,
            on_send_message=self.handle_send_message,
        )
        self.page.add(self.chat_view.container)
        
        # Load messages
        self.refresh_messages()
        self.page.update()
        
        # Set up auto-refresh for messages (polling every 2 seconds)
        self.page.run_task(self.auto_refresh_messages)
    
    def refresh_messages(self):
        """Refresh messages in current chat."""
        if not self.current_conversation_id or not self.chat_view:
            return
        
        messages = self.chat_service.get_messages(self.current_conversation_id)
        self.chat_view.update_messages(messages)
    
    async def auto_refresh_messages(self):
        """Auto-refresh messages every 2 seconds."""
        import asyncio
        while self.chat_view and self.current_conversation_id:
            await asyncio.sleep(2)
            self.refresh_messages()
    
    def handle_send_message(self, text: str):
        """Handle sending a message."""
        if not self.current_conversation_id:
            return
        
        success = self.chat_service.send_message(
            self.current_conversation_id,
            self.current_user.uid,
            self.current_user.username,
            text
        )
        
        if success:
            # Refresh messages immediately
            self.refresh_messages()
    
    def back_to_chat_list(self):
        """Go back to chat list."""
        self.current_conversation_id = None
        self.current_other_user = None
        self.chat_view = None
        self.show_chat_list()
    
    def handle_logout(self, e=None):
        """Handle user logout."""
        if self.current_user:
            self.auth_service.sign_out(self.current_user.uid)
            print(f"✓ Logged out: {self.current_user.username}")
            self.current_user = None
        self.show_login()



def main(page: ft.Page):
    """Application entry point."""
    # Initialize Firebase
    if not initialize_firebase():
        page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Icon("error_outline", size=64, color="red"),
                        ft.Text(
                            "Failed to connect to Firebase",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color="red",
                        ),
                        ft.Text(
                            "Please check your Firebase configuration in .env file",
                            size=14,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=16,
                ),
                expand=True,
                alignment=ft.alignment.center,
                padding=20,
            )
        )
        return
    
    # Create and run the app
    app = ChatApp(page)


if __name__ == "__main__":
    ft.app(target=main)

