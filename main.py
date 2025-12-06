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


class ChatApp:
    """Main application class."""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_user = None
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
    
    def show_login(self):
        """Show login screen."""
        # Placeholder for login view
        self.page.clean()
        self.page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "ChatApp",
                            size=32,
                            weight=ft.FontWeight.BOLD,
                        ),
                        ft.Text(
                            "Login screen coming soon...",
                            size=16,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                expand=True,
                alignment=ft.alignment.center,
            )
        )
        self.page.update()
    
    def show_chat_list(self):
        """Show chat list screen."""
        # Placeholder for chat list view
        pass
    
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
                        ft.Icon(ft.icons.ERROR_OUTLINE, size=64, color=ft.colors.RED),
                        ft.Text(
                            "Failed to connect to Firebase",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=ft.colors.RED,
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
