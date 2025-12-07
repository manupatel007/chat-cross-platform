"""
Individual chat view for messaging.
"""
import flet as ft
from config.app_config import (
    PRIMARY_COLOR,
    SENDER_BUBBLE_COLOR,
    RECEIVER_BUBBLE_COLOR,
    SENDER_TEXT_COLOR,
    RECEIVER_TEXT_COLOR,
    PADDING_MEDIUM,
    PADDING_SMALL,
)
from datetime import datetime


class ChatView:
    """Individual chat screen UI component."""
    
    def __init__(self, page: ft.Page, current_user, other_user, on_back, on_send_message):
        self.page = page
        self.current_user = current_user
        self.other_user = other_user
        self.on_back = on_back
        self.on_send_message = on_send_message
        
        # Messages list
        self.messages_column = ft.Column(
            spacing=PADDING_SMALL,
            scroll=ft.ScrollMode.AUTO,
            auto_scroll=True,
        )
        
        # Message input
        self.message_input = ft.TextField(
            hint_text="Type a message...",
            multiline=True,
            min_lines=1,
            max_lines=4,
            shift_enter=True,
            on_submit=self.handle_send,
            text_size=14,
            expand=True,
        )
        
        # Send button
        self.send_button = ft.IconButton(
            icon="send",
            icon_color="white",
            bgcolor=PRIMARY_COLOR,
            on_click=self.handle_send,
        )
        
        # Build the view
        self.container = self.build()
    
    def build(self):
        """Build the chat view."""
        return ft.Container(
            content=ft.Column(
                [
                    # App bar
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.IconButton(
                                    icon="arrow_back",
                                    icon_color="white",
                                    on_click=lambda _: self.on_back(),
                                ),
                                ft.CircleAvatar(
                                    content=ft.Text(
                                        self.other_user.username[0].upper(),
                                        color="white",
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    bgcolor="white24",
                                ),
                                ft.Column(
                                    [
                                        ft.Text(
                                            self.other_user.username,
                                            size=16,
                                            weight=ft.FontWeight.BOLD,
                                            color="white",
                                        ),
                                        ft.Text(
                                            "Online" if self.other_user.is_online else "Offline",
                                            size=12,
                                            color="white70",
                                        ),
                                    ],
                                    spacing=0,
                                ),
                            ],
                            spacing=PADDING_SMALL,
                        ),
                        bgcolor=PRIMARY_COLOR,
                        padding=PADDING_MEDIUM,
                    ),
                    
                    # Messages area
                    ft.Container(
                        content=self.messages_column,
                        expand=True,
                        padding=PADDING_MEDIUM,
                        bgcolor="grey_50",
                    ),
                    
                    # Message input area
                    ft.Container(
                        content=ft.Row(
                            [
                                self.message_input,
                                self.send_button,
                            ],
                            spacing=PADDING_SMALL,
                        ),
                        bgcolor="white",
                        padding=PADDING_MEDIUM,
                        border=ft.border.only(top=ft.BorderSide(1, "grey_300")),
                    ),
                ],
                spacing=0,
            ),
            expand=True,
        )
    
    def handle_send(self, e):
        """Handle sending a message."""
        text = self.message_input.value.strip()
        if not text:
            return
        
        # Send message
        self.on_send_message(text)
        
        # Clear input
        self.message_input.value = ""
        self.page.update()
    
    def update_messages(self, messages):
        """Update the messages list."""
        self.messages_column.controls.clear()
        
        if not messages:
            self.messages_column.controls.append(
                ft.Container(
                    content=ft.Text(
                        "No messages yet. Start the conversation!",
                        size=14,
                        color="grey_500",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    alignment=ft.alignment.center,
                    expand=True,
                )
            )
            self.page.update()
            return
        
        for msg in messages:
            is_sender = msg.sender_uid == self.current_user.uid
            
            # Format timestamp
            try:
                time_str = msg.timestamp.strftime("%I:%M %p")
            except:
                time_str = ""
            
            # Message bubble
            message_bubble = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            msg.text,
                            color=SENDER_TEXT_COLOR if is_sender else RECEIVER_TEXT_COLOR,
                            size=14,
                        ),
                        ft.Text(
                            time_str,
                            size=10,
                            color=SENDER_TEXT_COLOR if is_sender else RECEIVER_TEXT_COLOR,
                            opacity=0.7,
                        ),
                    ],
                    spacing=4,
                ),
                bgcolor=SENDER_BUBBLE_COLOR if is_sender else RECEIVER_BUBBLE_COLOR,
                border_radius=12,
                padding=ft.padding.symmetric(horizontal=12, vertical=8),
            )
            
            # Align message with width constraint
            self.messages_column.controls.append(
                ft.Row(
                    [
                        ft.Container(
                            content=message_bubble,
                            width=300,
                        )
                    ],
                    alignment=ft.MainAxisAlignment.END if is_sender else ft.MainAxisAlignment.START,
                )
            )
        
        self.page.update()
    
    def scroll_to_bottom(self):
        """Scroll messages to bottom."""
        self.messages_column.scroll_to(offset=-1, duration=100)
