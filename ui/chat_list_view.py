"""
Chat list view showing all conversations.
"""
import flet as ft
from config.app_config import (
    PRIMARY_COLOR,
    PADDING_MEDIUM,
    PADDING_SMALL,
)
from datetime import datetime


class ChatListView:
    """Chat list screen UI component."""
    
    def __init__(self, page: ft.Page, current_user, on_chat_click, on_logout, on_search_user):
        self.page = page
        self.current_user = current_user
        self.on_chat_click = on_chat_click
        self.on_logout = on_logout
        self.on_search_user = on_search_user
        
        # Conversations list
        self.conversations_column = ft.Column(
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
        )
        
        # Search field
        self.search_field = ft.TextField(
            hint_text="Search users...",
            prefix_icon="search",
            on_change=self.handle_search,
            text_size=14,
        )
        
        # Search results
        self.search_results = ft.Column(visible=False)
        
        # Build the view
        self.container = self.build()
    
    def build(self):
        """Build the chat list view."""
        return ft.Container(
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
                                    color="white",
                                ),
                                ft.Row(
                                    [
                                        ft.Text(
                                            f"{self.current_user.username}",
                                            size=14,
                                            color="white",
                                        ),
                                        ft.IconButton(
                                            icon="logout",
                                            icon_color="white",
                                            tooltip="Logout",
                                            on_click=lambda _: self.on_logout(),
                                        ),
                                    ],
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        bgcolor=PRIMARY_COLOR,
                        padding=PADDING_MEDIUM,
                    ),
                    
                    # Search bar
                    ft.Container(
                        content=self.search_field,
                        padding=PADDING_MEDIUM,
                    ),
                    
                    # Search results
                    self.search_results,
                    
                    # Conversations list
                    ft.Container(
                        content=self.conversations_column,
                        expand=True,
                    ),
                ],
                spacing=0,
            ),
            expand=True,
        )
    
    def handle_search(self, e):
        """Handle search input."""
        query = e.control.value.strip()
        if query:
            self.on_search_user(query)
        else:
            self.search_results.visible = False
            self.page.update()
    
    def show_search_results(self, users):
        """Display search results."""
        self.search_results.controls.clear()
        
        if not users:
            self.search_results.visible = False
            self.page.update()
            return
        
        for user in users:
            self.search_results.controls.append(
                ft.ListTile(
                    leading=ft.Icon("person", color=PRIMARY_COLOR),
                    title=ft.Text(user.username, weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text(user.email, size=12),
                    on_click=lambda e, u=user: self.start_chat_with_user(u),
                )
            )
        
        self.search_results.visible = True
        self.page.update()
    
    def start_chat_with_user(self, user):
        """Start a new chat with a user."""
        # Clear search
        self.search_field.value = ""
        self.search_results.visible = False
        self.page.update()
        
        # Navigate to chat
        self.on_chat_click(user.uid)
    
    def update_conversations(self, conversations, chat_service):
        """Update the conversations list."""
        self.conversations_column.controls.clear()
        
        if not conversations:
            self.conversations_column.controls.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Icon("chat_outlined", size=60, color="grey_400"),
                            ft.Text(
                                "No conversations yet",
                                size=18,
                                color="grey_600",
                            ),
                            ft.Text(
                                "Search for users above to start chatting",
                                size=14,
                                color="grey_500",
                            ),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    expand=True,
                    alignment=ft.alignment.center,
                    padding=PADDING_MEDIUM,
                )
            )
            self.page.update()
            return
        
        for conv in conversations:
            # Get other user's info
            other_uid = chat_service.get_other_user_in_conversation(
                conv["conversation_id"],
                self.current_user.uid
            )
            
            if not other_uid:
                continue
            
            other_user = chat_service.get_user_by_uid(other_uid)
            if not other_user:
                continue
            
            # Format timestamp
            try:
                timestamp = datetime.fromisoformat(conv.get("last_message_timestamp", ""))
                time_str = timestamp.strftime("%I:%M %p")
            except:
                time_str = ""
            
            # Create conversation tile
            self.conversations_column.controls.append(
                ft.Container(
                    content=ft.ListTile(
                        leading=ft.CircleAvatar(
                            content=ft.Text(
                                other_user.username[0].upper(),
                                color="white",
                                weight=ft.FontWeight.BOLD,
                            ),
                            bgcolor=PRIMARY_COLOR,
                        ),
                        title=ft.Text(
                            other_user.username,
                            weight=ft.FontWeight.BOLD,
                        ),
                        subtitle=ft.Text(
                            conv.get("last_message", "No messages yet")[:40] + "..." 
                            if len(conv.get("last_message", "")) > 40 
                            else conv.get("last_message", "No messages yet"),
                            size=13,
                            color="grey_600",
                        ),
                        trailing=ft.Text(time_str, size=12, color="grey_500"),
                        on_click=lambda e, uid=other_uid: self.on_chat_click(uid),
                    ),
                    border=ft.border.only(bottom=ft.BorderSide(1, "grey_200")),
                )
            )
        
        self.page.update()
