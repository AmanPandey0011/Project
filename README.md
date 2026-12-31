# Ask Any PDF

Ask questions about a PDF and get answers with page numbers.

## How it works
PyMuPDF → chunks → hybrid search (MiniLM + BM25) → reranking → Gemini

## Run it (Windows)
1. `py -m venv .venv`
2. `.venv\Scripts\python -m pip install -r requirements.txt`
3. Add `GEMINI_API_KEY=your_key` to a `.env` file
4. `.venv\Scripts\python app.py`

## Scanned pages
Pages with no text but an image are read using Gemini.
The page image is sent to Google, so avoid private documents.

## API
Run `.venv\Scripts\python -m uvicorn api:app`, then open http://127.0.0.1:8000/docs
- `POST /ask`: upload a PDF and a question
- `POST /invoice`: upload an invoice PDF and get JSON

## Automated tests
3 pytest tests run on every push with GitHub Actions.

## Docker
docker build -t ask-any-pdf .
docker run --rm --init -p 127.0.0.1:7860:7860 --env-file .env ask-any-pdf

## Test result
- Correct page in the top 3 for 16 of 17 questions (one PDF, small test).
- All 3 questions not covered by the notes were refused.
- Sending 5 chunks instead of 3 improved three weak answers.

## Planned
online deployment, vector database, monitoring

## Demo



https://github.com/user-attachments/assets/834a950f-cb08-4073-867a-0fb8b02b8888


