# VegAgent

VegAgent is a lightweight hackathon application that combines a simple web-based chat UI with a Python backend to route user requests across different AI-powered helper functions.

## What it is
- A hackathon project for rapid prototyping.
- A chat-style interface for VegAgent that handles tasks like:
  - web research,
  - PDF analysis,
  - Excel analysis,
  - request routing,
  - and more.
- Built using HTML/CSS/JavaScript for the frontend and Flask for the backend.

## Files
- `index.html` - front-end chat interface
- `style.css` - application styling
- `script.js` - client-side chat logic and API calls
- `main.py` - Flask backend server
- `Brancher.py` - request routing logic
- `challenge1.py` - internet research helper
- `challenge2.py` - content extraction helper
- `challenge3.py` - Excel analysis helper
- `challeng4.py` - PDF analysis helper
- `challange5.py` - request routing helper
- `ch6.pdf` - example PDF file used by the PDF analysis flow

## Setup
1. Copy the example environment file:

```bash
copy .env.example .env
```

2. Open `.env` and set your key:

```env
OPENAI_API_KEY=your-openai-api-key-here
```

3. Install Python dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Flask backend:

```bash
python main.py
```

5. Open `index.html` in your browser.

## Usage
- Type a message into the chat input.
- The frontend sends the message to the Flask backend at `http://127.0.0.1:5000/ask`.
- VegAgent decides which helper route to use and returns a formatted reply.

## Notes
- This project is intended for hackathon use and demonstration.
- Do not commit your `.env` file. The repository includes `.env.example` and `.gitignore` already.
- Temporary Python cache files (`__pycache__`) have been removed from the project cleanup.
