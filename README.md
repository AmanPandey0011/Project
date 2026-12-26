# Ask Any PDF

Ask questions about a PDF and get answers with page numbers.

## How it works
PyMuPDF → chunks → hybrid search (MiniLM + BM25) → reranking → Gemini

## Run it (Windows)
1. `py -m venv .venv`
2. `.venv\Scripts\python -m pip install -r requirements.txt`
3. Add `GEMINI_API_KEY=your_key` to a `.env` file
4. `.venv\Scripts\python app.py`

## Test result
Correct page in the top 3 for 5 of 5 test questions (a small test).

## Planned
OCR, invoice extraction, larger evaluation, FastAPI, Docker, deployment
