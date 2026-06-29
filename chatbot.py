#!/usr/bin/env python3
"""
Decode Labs - Project 1: Rule-Based AI Chatbot with GUI
========================================================

A deterministic, white-box conversational system designed for industrial training.
This chatbot demonstrates enterprise-grade intent recognition using O(1) hash map
lookup architecture, ensuring predictable performance and zero hallucination risk.

Now enhanced with a modern Tkinter GUI for improved user experience while
maintaining all core architectural principles.

Architecture Principles:
- Constant Time Complexity: O(1) dictionary lookup vs O(n) if-elif ladder
- Atomic Operations: Single .get() method for intent mapping and fallback
- Deterministic Control Flow: Complete traceability and predictability
- Input Sanitization: Normalized input pipeline for robust handling
- Event-Driven GUI: Tkinter-based desktop interface with no external dependencies

Author: Decode Labs Industrial Training Kit
Version: 2.0.0 (GUI Edition)
"""

import sys
import tkinter as tk
from tkinter import scrolledtext, messagebox


class RuleBasedChatbot:
    """
    Enterprise-grade rule-based chatbot implementing O(1) intent lookup.
    
    This class encapsulates the knowledge base, input processing pipeline,
    and conversation loop in a modular, maintainable structure.
    """
    
    def __init__(self):
        """Initialize the chatbot with the knowledge base and configuration."""
        self.knowledge_base = self._build_knowledge_base()
        self.exit_commands = {'exit', 'bye', 'quit', 'goodbye'}
    
    def _build_knowledge_base(self):
        """
        Construct the O(1) hash map knowledge base.
        
        Returns:
            dict: A dictionary mapping normalized user intents to bot responses.
        
        Technical Note:
            This dictionary structure provides O(1) constant time complexity for
            intent lookup. Unlike an if-elif ladder which would require O(n)
            sequential checks, dictionary lookup uses hash-based direct access,
            making it highly scalable for enterprise applications with hundreds
            or thousands of intents.
        """
        return {
            # Greeting Intents
            'hello': "Hello! Welcome to Decode Labs. How can I assist you today?",
            'hi': "Hi there! I'm your Decode Labs assistant. What would you like to know?",
            'hey': "Hey! Great to connect with you. How can I help?",
            
            # Help and Support Intents
            'help': "I can help you with information about our projects, training programs, "
                    "company details, or general inquiries. Just ask away!",
            'support': "For technical support, please contact our team at support@decodelabs.com "
                      "or describe your issue here for basic assistance.",
            
            # Project Information Intents
            'project': "Decode Labs specializes in cutting-edge AI/ML solutions, enterprise software "
                      "development, and digital transformation projects. Our portfolio includes "
                      "chatbots, predictive analytics, and automation systems.",
            'projects': "We have delivered 50+ successful projects across fintech, healthcare, "
                       "e-commerce, and education sectors. Each project follows industry best "
                       "practices and agile methodologies.",
            
            # Training Program Intents
            'training': "Our industrial training programs cover Python, Machine Learning, Web "
                       "Development, Data Science, and Cloud Computing. Programs include "
                       "hands-on projects and mentorship from industry experts.",
            'course': "We offer both beginner and advanced courses. Each course is designed "
                     "with industry-relevant curriculum and real-world project experience.",
            
            # Company Information Intents
            'company': "Decode Labs is a leading technology company founded in 2020, dedicated to "
                      "innovating AI solutions and nurturing the next generation of engineers. "
                      "We are headquartered in Tech Park with a global client base.",
            'about': "About Decode Labs: We bridge the gap between academic learning and "
                    "industry requirements through our comprehensive training programs and "
                    "enterprise solutions.",
            'contact': "You can reach us at: Email: info@decodelabs.com | Phone: +1-555-0123456 | "
                      "Address: 123 Innovation Drive, Tech Park, CA 94000",
            
            # Default Fallback Response
            'default': "I apologize, but I didn't quite understand that. Could you please rephrase "
                      "or try asking about our projects, training programs, company details, or "
                      "simply type 'help' for assistance?"
        }
    
    def _normalize_input(self, user_input):
        """
        Sanitize and normalize user input for consistent intent matching.
        
        Args:
            user_input (str): Raw input from the user.
        
        Returns:
            str: Normalized input in lowercase with stripped whitespace.
        
        Technical Note:
            This normalization pipeline ensures case-insensitive matching and
            removes leading/trailing whitespace, providing robust handling of
            arbitrary user input formatting.
        """
        return user_input.lower().strip()
    
    def _get_intent(self, normalized_input):
        """
        Perform atomic intent lookup with fallback using dictionary .get() method.
        
        Args:
            normalized_input (str): The sanitized user input.
        
        Returns:
            str: The appropriate response from the knowledge base.
        
        Technical Note:
            The .get() method provides atomic operation for intent lookup and
            fallback handling in a single step. This is more efficient and
            cleaner than separate key existence checks and conditional logic.
            Time Complexity: O(1) - Constant time hash-based lookup.
        """
        return self.knowledge_base.get(
            normalized_input,
            self.knowledge_base['default']
        )
    
    def _should_exit(self, normalized_input):
        """
        Check if the user input is an exit command.
        
        Args:
            normalized_input (str): The sanitized user input.
        
        Returns:
            bool: True if input is an exit command, False otherwise.
        """
        return normalized_input in self.exit_commands
    
    def process_message(self, user_input):
        """
        Process a single user message and return the bot's response.
        
        This method is designed to be called by the GUI layer. It handles
        input sanitization, intent lookup, and exit detection in a single
        operation, making it suitable for event-driven architectures.
        
        Args:
            user_input (str): Raw input from the user.
        
        Returns:
            tuple: (response: str, should_exit: bool)
                   - response: The bot's response message
                   - should_exit: Whether the conversation should terminate
        """
        # Input Sanitization Pipeline
        normalized_input = self._normalize_input(user_input)
        
        # Exit Strategy - Clean Break Detection
        if self._should_exit(normalized_input):
            return "Thank you for using Decode Labs Chatbot. Goodbye!", True
        
        # Intent Lookup with Atomic Fallback
        response = self._get_intent(normalized_input)
        
        return response, False


class ChatbotGUI:
    """
    Modern Tkinter-based GUI wrapper for the Rule-Based Chatbot.
    
    This class provides a clean, dark-themed desktop interface for interacting
    with the chatbot while preserving all core architectural principles including
    O(1) dictionary lookup and deterministic control flow.
    
    GUI Features:
    - Dark charcoal theme with crisp text
    - Scrollable chat display area
    - Input field with Send button
    - Enter key binding for quick message sending
    - Clean window close on exit commands
    """
    
    # Color Scheme - Modern Dark Theme
    BG_COLOR = "#2E2E2E"              # Charcoal/Dark Gray background
    FG_COLOR = "#F0F0F0"              # Light gray/white text
    ACCENT_COLOR = "#4A90E2"          # Blue accent for buttons
    BUTTON_HOVER = "#357ABD"          # Darker blue for hover state
    USER_MSG_COLOR = "#4A90E2"        # Blue for user messages
    BOT_MSG_COLOR = "#50C878"         # Green for bot responses
    INPUT_BG = "#3E3E3E"              # Slightly lighter for input field
    
    def __init__(self, root):
        """
        Initialize the GUI with the chatbot backend.
        
        Args:
            root (tk.Tk): The main Tkinter window instance.
        """
        self.root = root
        self.chatbot = RuleBasedChatbot()
        self._setup_window()
        self._create_widgets()
        self._display_welcome_message()
    
    def _setup_window(self):
        """
        Configure the main window properties.
        
        Sets the window title, geometry, and applies the dark theme
        color scheme to the root window.
        """
        self.root.title("Decode Labs AI Chatbot - Project 1")
        self.root.geometry("600x500")
        self.root.configure(bg=self.BG_COLOR)
        self.root.resizable(True, True)
        
        # Center window on screen
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def _create_widgets(self):
        """
        Create and layout all GUI widgets.
        
        This method constructs the chat display area, input field,
        send button, and applies appropriate styling and event bindings.
        """
        # Chat Display Area (Scrollable)
        self.chat_display = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            bg=self.BG_COLOR,
            fg=self.FG_COLOR,
            font=("Segoe UI", 10),
            padx=15,
            pady=15,
            relief=tk.FLAT,
            highlightthickness=0
        )
        self.chat_display.pack(
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=(10, 5)
        )
        self.chat_display.config(state=tk.DISABLED)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        input_frame.pack(fill=tk.X, padx=10, pady=(5, 10))
        
        # Input Field
        self.input_field = tk.Entry(
            input_frame,
            bg=self.INPUT_BG,
            fg=self.FG_COLOR,
            font=("Segoe UI", 10),
            insertbackground=self.FG_COLOR,
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=self.ACCENT_COLOR,
            highlightcolor=self.ACCENT_COLOR
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.input_field.bind('<Return>', self._on_enter_key)
        
        # Send Button
        self.send_button = tk.Button(
            input_frame,
            text="Send",
            bg=self.ACCENT_COLOR,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            command=self._send_message,
            width=10
        )
        self.send_button.pack(side=tk.RIGHT)
        
        # Button hover effect
        self.send_button.bind('<Enter>', lambda e: self.send_button.config(bg=self.BUTTON_HOVER))
        self.send_button.bind('<Leave>', lambda e: self.send_button.config(bg=self.ACCENT_COLOR))
    
    def _display_welcome_message(self):
        """
        Display the initial welcome message in the chat area.
        """
        welcome = (
            "Welcome to Decode Labs AI Chatbot! 🤖\n\n"
            "I can help you with information about:\n"
            "• Our projects and services\n"
            "• Training programs and courses\n"
            "• Company details and contact info\n\n"
            "Type 'help' for assistance or 'exit' to close.\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        )
        self._add_message(welcome, is_bot=True)
    
    def _add_message(self, message, is_bot=True):
        """
        Add a message to the chat display area.
        
        Args:
            message (str): The message content to display.
            is_bot (bool): True if this is a bot message, False if user message.
        """
        self.chat_display.config(state=tk.NORMAL)
        
        # Configure tag for message color
        tag = "bot_msg" if is_bot else "user_msg"
        color = self.BOT_MSG_COLOR if is_bot else self.USER_MSG_COLOR
        
        self.chat_display.tag_config(tag, foreground=color)
        
        # Add message with appropriate prefix
        prefix = "🤖 Bot: " if is_bot else "👤 You: "
        self.chat_display.insert(tk.END, prefix + message + "\n\n", tag)
        
        # Auto-scroll to bottom
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def _send_message(self):
        """
        Handle the Send button click event.
        
        Retrieves user input, processes it through the chatbot backend,
        displays the response, and handles exit conditions.
        """
        user_input = self.input_field.get().strip()
        
        if not user_input:
            return  # Ignore empty messages
        
        # Display user message
        self._add_message(user_input, is_bot=False)
        
        # Clear input field
        self.input_field.delete(0, tk.END)
        
        # Process message through chatbot backend
        response, should_exit = self.chatbot.process_message(user_input)
        
        # Display bot response
        self._add_message(response, is_bot=True)
        
        # Handle exit condition
        if should_exit:
            self.root.after(1500, self.root.destroy)  # Close window after 1.5 seconds
    
    def _on_enter_key(self, event):
        """
        Handle the Enter key press event in the input field.
        
        Args:
            event: The tkinter event object.
        """
        self._send_message()
        return "break"  # Prevent default newline behavior


def main():
    """
    Entry point for the Decode Labs Rule-Based Chatbot GUI application.
    
    This function initializes the Tkinter root window, creates the GUI instance,
    and starts the event-driven main loop. It also handles any unexpected errors gracefully.
    """
    try:
        root = tk.Tk()
        app = ChatbotGUI(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror(
            "Error",
            f"An unexpected error occurred:\n{e}\n\nPlease contact support@decodelabs.com"
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
