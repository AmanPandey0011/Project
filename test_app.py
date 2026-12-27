from types import SimpleNamespace

import pymupdf

import extract
import rag


def make_pdf(path, texts):
    doc = pymupdf.open()
    for text in texts:
        doc.new_page().insert_text((72, 72), text)
    doc.save(path)
    return str(path)


def test_search_finds_right_page(tmp_path):
    pdf = make_pdf(tmp_path / "a.pdf", [
        "A firewall filters network traffic.",
        "A banana is a yellow fruit.",
    ])
    index = rag.build_index(pdf)
    assert rag.search(index, "What is a firewall?")[0]["page"] == 1


def test_invoice_lists_missing_fields(tmp_path, monkeypatch):
    pdf = make_pdf(tmp_path / "b.pdf", ["Sharma Stationers TOTAL Rs 100"])
    fake = SimpleNamespace(text='{"shop_name": "Sharma", "date": null, "total": 100}')
    monkeypatch.setattr(rag.client.models, "generate_content", lambda **kwargs: fake)

    assert extract.extract(pdf)["missing"] == ["date"]


def test_blank_pdf_is_rejected(tmp_path):
    pdf = make_pdf(tmp_path / "c.pdf", [""])
    try:
        rag.build_index(pdf)
        assert False, "expected an error"
    except ValueError:
        pass