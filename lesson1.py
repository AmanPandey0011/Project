import pymupdf

doc = pymupdf.open("notes.pdf")

print("Pages:", len(doc))
print(doc[0].get_text()[:300])