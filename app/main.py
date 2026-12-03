from pathlib import Path
from typing import Literal
from io import BytesIO
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pypdf import PdfReader
from pydantic import BaseModel, Field
from .analysis import compare

app = FastAPI(title='SmartCV', version='1.0.0')
STATIC = Path(__file__).parent/'static'
app.mount('/static', StaticFiles(directory=STATIC), name='static')
MAX_BYTES = 3*1024*1024
Language = Literal["auto", "en", "tr"]

class TextRequest(BaseModel):
    cv: str = Field(min_length=10, max_length=60000)
    job: str = Field(min_length=10, max_length=20000)
    language: Language = "auto"

@app.get('/', include_in_schema=False)
def home(): return FileResponse(STATIC/'index.html')

def result(cv,job,language):
    try: return compare(cv,job,language)
    except ValueError as e: raise HTTPException(422,str(e)) from e

@app.post('/api/analyze')
def analyze(body: TextRequest): return result(body.cv,body.job,body.language)

@app.post('/api/analyze/pdf')
def analyze_pdf(job: str = Form(min_length=10,max_length=20000), file: UploadFile = File(...), language: Language = Form("auto")):
    data = file.file.read(MAX_BYTES+1)
    if len(data)>MAX_BYTES: raise HTTPException(413,'PDF must be at most 3 MB.')
    if not data.startswith(b'%PDF-'): raise HTTPException(415,'Expected a PDF file.')
    try:
        reader = PdfReader(BytesIO(data))
        if reader.is_encrypted or len(reader.pages)>15: raise ValueError('Encrypted or too many pages')
        cv = '\n'.join(p.extract_text() or '' for p in reader.pages)
    except Exception as e: raise HTTPException(422,'PDF must be readable, unencrypted and at most 15 pages.') from e
    if len(cv.strip())<10 or len(cv)>60000: raise HTTPException(422,'No usable text, or text exceeds the limit. Scanned PDFs need OCR first.')
    return result(cv,job,language)
