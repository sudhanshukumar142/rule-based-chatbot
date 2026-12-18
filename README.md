# Rule-Based AI Chatbot

A simple chatbot built in Python for DecodeLabs AI Project 1.

## Features
- Continuous input loop using `while True`
- Input sanitization (`.lower().strip()`)
- Dictionary-based knowledge base with 5+ intents
- Fallback response for unknown inputs
- Clean exit with the `bye` command

## How to run
python chatbot.py

## Design
Input (sanitize) -> Process (dictionary lookup) -> Output (reply)
