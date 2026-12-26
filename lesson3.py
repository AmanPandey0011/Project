import pymupdf
from sentence_transformers import SentenceTransformer

doc = pymupdf.open("notes.pdf")
chunks = []
for number, page in enumerate(doc, start=1):
    text = page.get_text().strip()
    for start in range(0, len(text), 400):
        chunks.append({"page": number, "text": text[start:start + 500]})

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode([c["text"] for c in chunks])
print("Shape:", embeddings.shape)

question = input("Ask a question: ")
scores = model.similarity(model.encode(question), embeddings)[0]

for i in scores.argsort(descending=True)[:3]:
    c = chunks[int(i)]
    print("\n--- Page", c["page"], "---")
    print(c["text"][:200])