import rag

tests = [
    ("What is Secure Socket Layer?", [148]),       # put your real pages in [ ]
    ("What are Dual Signature ?", [160]),
    ("What is a Firewalls?", [173]),
    ("What is Firewall Configurations?", [178]),
    ("What is Types of Viruses ?", [170]),
]

index = rag.build_index("notes.pdf")
correct = 0

for question, right_pages in tests:
    found = [c["page"] for c in rag.search(index, question)]
    hit = any(page in right_pages for page in found)
    correct += hit
    print("PASS" if hit else "MISS", question, "found", found, "expected", right_pages)

print("Score:", correct, "out of", len(tests))