import pymupdf
from pydantic import BaseModel

import rag


class Invoice(BaseModel):
    shop_name: str | None
    date: str | None
    total: float | None


def extract(pdf_path):
    with pymupdf.open(pdf_path) as doc:
        text = "\n".join(rag.read_page(page) for page in doc)

    response = rag.client.models.generate_content(
        model=rag.LLM,
        contents="Extract the invoice details. Use null for anything missing. "
                 "Do not guess or calculate.\n\n" + text,
        config={"response_mime_type": "application/json", "response_schema": Invoice},
    )
    invoice = Invoice.model_validate_json(response.text)
    result = invoice.model_dump()
    result["missing"] = [name for name, value in result.items() if value is None]
    return result