import pymupdf

doc = pymupdf.open("notes.pdf")
chunks = []

for number, page in enumerate(doc, start=1):
    text = page.get_text().strip()
    for start in range(0, len(text), 400):
        chunks.append({"page": number, "text": text[start:start + 500]})

print("Pages:", len(doc))
print("Chunks:", len(chunks))
print(chunks[1])