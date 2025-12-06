"""
Registration view for the chat application.
"""
import flet as ft
from config.app_config import (
    PRIMARY_COLOR,
    ERROR_COLOR,
    SUCCESS_COLOR,
    PADDING_MEDIUM,
    PADDING_LARGE,
)


class RegisterView:
    """Registration screen UI component."""
    
    def __init__(self, page: ft.Page, on_register, on_login_click):
        self.page = page
        self.on_register = on_register
        self.on_login_click = on_login_click
        
        # Input fields
        self.username_field = ft.TextField(
            label="Username",
            hint_text="Choose a username",
            autofocus=True,
            prefix_icon="person",
            text_size=16,
        )
        
        self.email_field = ft.TextField(
            label="Email",
            hint_text="Enter your email",
            prefix_icon="email",
            keyboard_type=ft.KeyboardType.EMAIL,
            text_size=16,
        )
        
        self.password_field = ft.TextField(
            label="Password",
            hint_text="Enter your password (min 6 characters)",
            password=True,
            can_reveal_password=True,
            prefix_icon="lock",
            text_size=16,
        )
        
        self.confirm_password_field = ft.TextField(
            label="Confirm Password",
            hint_text="Re-enter your password",
            password=True,
            can_reveal_password=True,
            prefix_icon="lock_outline",
            text_size=16,
        )
        
        # Error/Success text
        self.error_text = ft.Text(
            "",
            color=ERROR_COLOR,
            size=14,
            visible=False,
        )
        
        # Register button
        self.register_button = ft.ElevatedButton(
            "Create Account",
            on_click=self.handle_register,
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
        """Build the registration view."""
        return ft.Container(
            content=ft.Column(
                [
                    # Header
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.IconButton(
                                    icon="arrow_back",
                                    on_click=lambda _: self.on_login_click(),
                                    tooltip="Back to login",
                                ),
                                ft.Icon(
                                    "chat_bubble_rounded",
                                    size=60,
                                    color=PRIMARY_COLOR,
                                ),
                                ft.Text(
                                    "Create Account",
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color=PRIMARY_COLOR,
                                ),
                                ft.Text(
                                    "Sign up to get started",
                                    size=14,
                                    color="grey_700",
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=8,
                        ),
                        padding=ft.padding.only(bottom=PADDING_LARGE),
                    ),
                    
                    # Registration form
                    ft.Container(
                        content=ft.Column(
                            [
                                self.username_field,
                                self.email_field,
                                self.password_field,
                                self.confirm_password_field,
                                self.error_text,
                                self.loading,
                                self.register_button,
                                
                                # Login link
                                ft.Container(
                                    content=ft.Row(
                                        [
                                            ft.Text("Already have an account?"),
                                            ft.TextButton(
                                                "Sign In",
                                                on_click=lambda _: self.on_login_click(),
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
                scroll=ft.ScrollMode.AUTO,
            ),
            expand=True,
            alignment=ft.alignment.center,
            bgcolor="grey_100",
            padding=PADDING_LARGE,
        )
    
    def handle_register(self, e):
        """Handle registration button click."""
        username = self.username_field.value
        email = self.email_field.value
        password = self.password_field.value
        confirm_password = self.confirm_password_field.value
        
        # Validation
        if not username or not email or not password or not confirm_password:
            self.show_error("Please fill in all fields")
            return
        
        if len(username) < 3:
            self.show_error("Username must be at least 3 characters")
            return
        
        if len(password) < 6:
            self.show_error("Password must be at least 6 characters")
            return
        
        if password != confirm_password:
            self.show_error("Passwords do not match")
            return
        
        # Show loading
        self.set_loading(True)
        
        # Call register callback
        self.on_register(email, password, username)
    
    def show_error(self, message: str):
        """Display error message."""
        self.error_text.value = message
        self.error_text.color = ERROR_COLOR
        self.error_text.visible = True
        self.set_loading(False)
        self.page.update()
    
    def show_success(self, message: str):
        """Display success message."""
        self.error_text.value = message
        self.error_text.color = SUCCESS_COLOR
        self.error_text.visible = True
        self.page.update()
    
    def clear_error(self):
        """Clear error/success message."""
        self.error_text.value = ""
        self.error_text.visible = False
        self.page.update()
    
    def set_loading(self, loading: bool):
        """Set loading state."""
        self.loading.visible = loading
        self.register_button.disabled = loading
        self.username_field.disabled = loading
        self.email_field.disabled = loading
        self.password_field.disabled = loading
        self.confirm_password_field.disabled = loading
        self.page.update()
    
    def clear_fields(self):
        """Clear input fields."""
        self.username_field.value = ""
        self.email_field.value = ""
        self.password_field.value = ""
        self.confirm_password_field.value = ""
        self.clear_error()
        self.page.update()

