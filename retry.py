import rag

index = rag.build_index("notes.pdf")
for question in ["Explain authentication.", "What is a digital signature?", "What are intruders?"]:
    print("\n###", question)
    print(rag.answer(index, question))