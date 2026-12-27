import time

import rag

tests = [
    ("Why do we need information security?", [2]),
    ("What are threat categories?", [3]),
    ("What is a security attack?", [4]),
    ("Explain confidentiality.", [6]),
    ("Explain authentication.", [7]),
    ("Explain integrity.", [7]),
    ("Explain non-repudiation.", [8]),
    ("Explain Data Encryption Standard (DES).", [30]),
    ("What is Advanced Encryption Standard (AES)?", [38]),
    ("Explain message authentication.", [67]),
    ("Explain message encryption.", [67, 68]),
    ("What is a digital signature?", [88, 89]),
    ("Explain biometric authentication.", [106, 107]),
    ("Explain IP Security (IPSec).", [123, 124, 125]),
    ("What is a firewall?", [173]),
    ("What is a dual signature?", [160]),
    ("What are intruders?", [163]),
    ("Who invented the telephone?", []),
    ("Who won the Cricket World Cup 2026?", []),
    ("Who is the current Prime Minister of India?", []),
]

index = rag.build_index("notes.pdf")
hits = total = 0

with open("results.txt", "w", encoding="utf-8") as report:
    for number, (question, right_pages) in enumerate(tests, start=1):
        found = [c["page"] for c in rag.search(index, question)]
        status = "NO-ANSWER TEST"
        if right_pages:
            total += 1
            hit = any(page in right_pages for page in found)
            hits += hit
            status = "PASS" if hit else "MISS"

        try:
            reply = rag.answer(index, question)
        except Exception as error:
            reply = f"ERROR: {error}"

        line = f"{number}. {status} | {question} | found {found} | expected {right_pages}"
        print(line)
        report.write(f"{line}\n{reply}\n\n")
        time.sleep(5)  # stay within the free limit

    summary = f"Right page in top 3: {hits} out of {total}"
    print(summary)
    report.write(summary + "\n")