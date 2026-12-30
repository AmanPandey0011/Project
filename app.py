"""The screen of the app."""
import os
import gradio as gr

import rag
import extract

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


ask_tab = gr.Interface(
    fn=chat,
    inputs=[gr.File(label="PDF", file_types=[".pdf"]), gr.Textbox(label="Question")],
    outputs=gr.Textbox(label="Answer"),
)
invoice_tab = gr.Interface(
    fn=extract.extract,
    inputs=gr.File(label="Invoice PDF", file_types=[".pdf"]),
    outputs=gr.JSON(label="Details"),
)
password = os.getenv("APP_PASSWORD")
gr.TabbedInterface([ask_tab, invoice_tab], ["Ask", "Invoice"], title="Ask Any PDF").launch(share=bool(password), auth=("guest", password) if password else None)