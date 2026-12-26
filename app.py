"""The screen of the app."""
import gradio as gr

import rag

indexes = {}  # remembers PDFs already processed


def chat(pdf, question):
    if not pdf or not question.strip():
        return "Please upload a PDF and type a question."
    try:
        if pdf not in indexes:
            indexes[pdf] = rag.build_index(pdf)
        return rag.answer(indexes[pdf], question)
    except Exception as error:
        return f"Something went wrong: {error}"


gr.Interface(
    fn=chat,
    inputs=[gr.File(label="PDF", file_types=[".pdf"]), gr.Textbox(label="Question")],
    outputs=gr.Textbox(label="Answer"),
    title="Ask Any PDF",
).launch()
