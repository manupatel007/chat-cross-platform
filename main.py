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
from ui.login_view import LoginView
from ui.register_view import RegisterView


class ChatApp:
    """Main application class."""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_user = None
        self.auth_service = AuthService()
        
        # Views
        self.login_view = None
        self.register_view = None
        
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
        self.page.add(
            ft.Container(
                content=ft.Column(
                    [
                        # App bar
                        ft.Container(
                            content=ft.Row(
                                [
                                    ft.Text(
                                        "ChatApp",
                                        size=24,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Row(
                                        [
                                            ft.Text(
                                                f"Welcome, {self.current_user.username}!",
                                                size=14,
                                            ),
                                            ft.IconButton(
                                                icon="logout",
                                                tooltip="Logout",
                                                on_click=self.handle_logout,
                                            ),
                                        ],
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                            bgcolor="primary",
                            padding=16,
                        ),
                        
                        # Placeholder for chat list
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Icon(
                                        "chat_outlined",
                                        size=80,
                                        color="grey400",
                                    ),
                                    ft.Text(
                                        "No conversations yet",
                                        size=20,
                                        color="grey600",
                                    ),
                                    ft.Text(
                                        "Chat list view coming soon...",
                                        size=14,
                                        color="grey500",
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                            expand=True,
                            alignment=ft.alignment.center,
                        ),
                    ],
                ),
                expand=True,
            )
        )
        self.page.update()
    
    def handle_logout(self, e):
        """Handle user logout."""
        if self.current_user:
            self.auth_service.sign_out(self.current_user.uid)
            print(f"✓ Logged out: {self.current_user.username}")
            self.current_user = None
        self.show_login()
    
    def show_chat(self, conversation_id: str):
        """Show individual chat screen."""
        # Placeholder for chat view
        pass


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

