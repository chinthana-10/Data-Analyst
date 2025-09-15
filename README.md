# Iron Lady FAQ Chatbot

This is a simple rule-based chatbot built with Flask to answer frequently asked questions about Iron Lady programs.

## Features
- Rule-based keyword matching for FAQs
- Minimal front-end using HTML + JavaScript
- Ready to deploy locally

## Installation & Running

1. Clone or unzip this folder.
2. Create a Python virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .\.venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Flask app:
   ```bash
   python app.py
   ```
5. Open your browser at: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Usage
- Type questions like: *What programs do you offer?*, *Is it online or offline?*, *Do you give certificates?*
- The bot will respond with predefined answers.

## Next Steps
- Add OpenAI GPT integration for smarter responses.
- Deploy on Render/Heroku/Netlify with backend API.
