"""Read a PDF, search it, and answer questions from it."""
import os
import re

import pymupdf
from dotenv import load_dotenv
from google import genai
from google.genai import types
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder, SentenceTransformer

load_dotenv()  # reads your key from the .env file
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
embedder = SentenceTransformer("all-MiniLM-L6-v2")
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2")
LLM = "gemini-3.1-flash-lite"


def words(text):
    return re.findall(r"\w+", text.lower())

def read_page(page):
    """Return the page text, using OCR if the page is a picture."""
    text = page.get_text().strip()
    if text or not page.get_images():
        return text
    image = page.get_pixmap(dpi=150).tobytes("png")
    response = client.models.generate_content(
        model=LLM,
        contents=[types.Part.from_bytes(data=image, mime_type="image/png"),
                  "Write out all the text in this image. Return only the text."],
    )
    return (response.text or "").strip()

def build_index(pdf_path):
    """Cut the PDF into chunks and prepare both kinds of search."""
    chunks = []
    with pymupdf.open(pdf_path) as doc:
        for number, page in enumerate(doc, start=1):
            text = read_page(page)
            for start in range(0, len(text), 400):
                chunks.append({"page": number, "text": text[start:start + 500]})
    if not chunks:
        raise ValueError("No text found. This PDF may be scanned.")
    texts = [c["text"] for c in chunks]
    return {
        "chunks": chunks,
        "embeddings": embedder.encode(texts),
        "bm25": BM25Okapi([words(t) for t in texts]),
    }


def search(index, question, top=3):
    """Hybrid search followed by reranking."""
    chunks = index["chunks"]
    scores = embedder.similarity(embedder.encode(question), index["embeddings"])[0]
    meaning = scores.argsort(descending=True).tolist()
    keyword = index["bm25"].get_scores(words(question)).argsort()[::-1].tolist()

    ids = list(set(meaning[:20] + keyword[:20]))
    ranked = reranker.predict([(question, chunks[i]["text"]) for i in ids])
    return [chunks[ids[j]] for j in ranked.argsort()[::-1][:top]]


def answer(index, question):
    context = "\n\n".join(f"[Page {c['page']}] {c['text']}" for c in search(index, question, top=5))
    prompt = (
        "Answer only from the notes below and mention the page number. "
        "If the answer is not there, say you don't know.\n\n"
        f"Notes:\n{context}\n\nQuestion: {question}"
    )
    return client.models.generate_content(model=LLM, contents=prompt).text
