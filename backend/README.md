# Wardrobe Helper Backend

FastAPI backend for the Wardrobe Helper mobile app.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file based on `.env.example` and fill in your credentials:
- Supabase URL and keys
- OpenAI API key

3. Run the server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

