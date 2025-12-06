"""
Login view for the chat application.
"""
import flet as ft
from config.app_config import (
    PRIMARY_COLOR,
    ERROR_COLOR,
    PADDING_MEDIUM,
    PADDING_LARGE,
)


class LoginView:
    """Login screen UI component."""
    
    def __init__(self, page: ft.Page, on_login, on_register_click):
        self.page = page
        self.on_login = on_login
        self.on_register_click = on_register_click
        
        # Input fields
        self.email_field = ft.TextField(
            label="Email",
            hint_text="Enter your email",
            autofocus=True,
            prefix_icon="email",
            keyboard_type=ft.KeyboardType.EMAIL,
            text_size=16,
        )
        
        self.password_field = ft.TextField(
            label="Password",
            hint_text="Enter your password",
            password=True,
            can_reveal_password=True,
            prefix_icon="lock",
            text_size=16,
        )
        
        # Error text
        self.error_text = ft.Text(
            "",
            color=ERROR_COLOR,
            size=14,
            visible=False,
        )
        
        # Login button
        self.login_button = ft.ElevatedButton(
            "Login",
            on_click=self.handle_login,
            style=ft.ButtonStyle(
                color="white",
                bgcolor=PRIMARY_COLOR,
                padding=PADDING_MEDIUM,
            ),
            width=300,
            height=50,
        )
        
        # Loading indicator
        self.loading = ft.ProgressRing(visible=False)
        
        # Build the view
        self.container = self.build()
    
    def build(self):
        """Build the login view."""
        return ft.Container(
            content=ft.Column(
                [
                    # Logo/Title
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Icon(
                                    "chat_bubble_rounded",
                                    size=80,
                                    color=PRIMARY_COLOR,
                                ),
                                ft.Text(
                                    "ChatApp",
                                    size=32,
                                    weight=ft.FontWeight.BOLD,
                                    color=PRIMARY_COLOR,
                                ),
                                ft.Text(
                                    "Connect with friends instantly",
                                    size=14,
                                    color="grey_700",
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=8,
                        ),
                        padding=ft.padding.only(bottom=PADDING_LARGE),
                    ),
                    
                    # Login form
                    ft.Container(
                        content=ft.Column(
                            [
                                self.email_field,
                                self.password_field,
                                self.error_text,
                                self.loading,
                                self.login_button,
                                
                                # Register link
                                ft.Container(
                                    content=ft.Row(
                                        [
                                            ft.Text("Don't have an account?"),
                                            ft.TextButton(
                                                "Sign Up",
                                                on_click=lambda _: self.on_register_click(),
                                            ),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                    ),
                                    padding=ft.padding.only(top=PADDING_MEDIUM),
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=PADDING_MEDIUM,
                        ),
                        width=350,
                        padding=PADDING_LARGE,
                        border_radius=10,
                        bgcolor="white",
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=10,
                            color="black12",
                        ),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=PADDING_LARGE,
            ),
            expand=True,
            alignment=ft.alignment.center,
            bgcolor="grey_100",
            padding=PADDING_LARGE,
        )
    
    def handle_login(self, e):
        """Handle login button click."""
        email = self.email_field.value
        password = self.password_field.value
        
        # Validation
        if not email or not password:
            self.show_error("Please enter both email and password")
            return
        
        # Show loading
        self.set_loading(True)
        
        # Call login callback
        self.on_login(email, password)
    
    def show_error(self, message: str):
        """Display error message."""
        self.error_text.value = message
        self.error_text.visible = True
        self.set_loading(False)
        self.page.update()
    
    def clear_error(self):
        """Clear error message."""
        self.error_text.value = ""
        self.error_text.visible = False
        self.page.update()
    
    def set_loading(self, loading: bool):
        """Set loading state."""
        self.loading.visible = loading
        self.login_button.disabled = loading
        self.email_field.disabled = loading
        self.password_field.disabled = loading
        self.page.update()
    
    def clear_fields(self):
        """Clear input fields."""
        self.email_field.value = ""
        self.password_field.value = ""
        self.clear_error()
        self.page.update()

