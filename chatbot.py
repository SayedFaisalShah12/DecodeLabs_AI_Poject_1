#!/usr/bin/env python3
"""
DecodeLabs Industrial Training - Project 1: Rule-Based AI Chatbot
A deterministic, rule-based chatbot designed for O(1) constant-time lookup.
"""

import sys

# Predefined dictionary-based knowledge base (Hash Map for O(1) lookup)
# Supporting lowercase keys for direct match mapping.
KNOWLEDGE_BASE = {
    # Greetings
    "hello": "Hello! I am your rule-based AI assistant. How can I help you today?",
    "hi": "Hi there! Welcome to DecodeLabs chatbot. Ask me about my commands!",
    "hey": "Hey! Nice to meet you. How is your day going?",
    
    # Information & Commands
    "about": "I am a Rule-Based AI Chatbot (Project 1) built for DecodeLabs. I showcase O(1) lookup efficiency.",
    "info": "This chatbot is designed to run in a continuous CLI loop with zero dependency overhead.",
    "help": "Here are the commands you can type:\n - 'hello' / 'hi' / 'hey': Friendly greetings\n - 'about' / 'info': Details about me\n - 'joke': Get a quick laugh\n - 'fact': Learn something new\n - 'who are you': Meet the bot\n - 'exit' / 'bye': Close the session",
    
    # Utilities & Fun
    "who are you": "I am the Logic Skeleton - a deterministic white-box chatbot engineered with strict rules.",
    "joke": "Why do programmers wear glasses? Because they can't C#!",
    "fact": "Did you know? The first computer bug was a real moth found trapped in a relay by Grace Hopper in 1947.",
}

# Predefined exit commands to break the loop
EXIT_COMMANDS = {"exit", "bye"}

# Fallback response for unmatched user input
FALLBACK_RESPONSE = (
    "I'm sorry, I don't understand that command. "
    "Type 'help' to see a list of predefined commands I can respond to."
)

def welcome_banner():
    """Prints a styled welcome message when the program starts."""
    print("=" * 60)
    print("           [BOT] DECODELABS RULE-BASED AI CHATBOT [BOT]")
    print("                   [Project 1 Foundation]")
    print("=" * 60)
    print("System: Online. Type 'help' for options or 'exit' to quit.\n")

def run_chatbot():
    """Starts the continuous loop for input processing and execution."""
    welcome_banner()
    
    while True:
        try:
            # 1. Input Loop: Prompt the user for input
            raw_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            # Gracefully handle Ctrl+C or Ctrl+D exits
            print("\n\nSystem: Session interrupted. Goodbye!")
            sys.exit(0)
        
        # 2. Sanitization: Normalize input (lowercase & strip whitespace)
        cleaned_input = raw_input.lower().strip()
        
        # 3. Exit Strategy: Check for termination command
        if cleaned_input in EXIT_COMMANDS:
            print("System: Thank you for chatting. Goodbye!")
            break
            
        # Skip empty inputs without invoking the fallback
        if not cleaned_input:
            continue
            
        # 4 & 5. Lookup & Fallback: O(1) retrieval with default fallback
        reply = KNOWLEDGE_BASE.get(cleaned_input, FALLBACK_RESPONSE)
        
        # Output the response
        print(f"Bot: {reply}\n")

if __name__ == "__main__":
    run_chatbot()
