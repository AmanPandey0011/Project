import os
import shutil
import tempfile

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

import extract
import rag

app = FastAPI(title="Ask Any PDF API")


def save(file, folder):
    path = os.path.join(folder, "upload.pdf")
    with open(path, "wb") as out:
        shutil.copyfileobj(file.file, out)
    return path


@app.post("/ask")
def ask(file: UploadFile = File(...), question: str = Form(...)):
    with tempfile.TemporaryDirectory() as folder:
        try:
            index = rag.build_index(save(file, folder))
            return {"question": question, "answer": rag.answer(index, question)}
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error))


@app.post("/invoice")
def invoice(file: UploadFile = File(...)):
    with tempfile.TemporaryDirectory() as folder:
        try:
            return extract.extract(save(file, folder))
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error))