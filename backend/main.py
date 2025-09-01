from fastapi import FastAPI, response
from pydantic import BaseModel
from weasyprint import HTML
import io

app = FastAPI()

class PDFRequest(BaseModel):
    title: str
    content: str
    
@app.post("/generate-pdf")
async def generate_pdf(data: PDFRequest):
    html_content = f"""
    <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; }}
                h1 {{ color: #0077cc; }}
            </style>
        </head>
        <body>
            <h1>{data.title}</h1>
            <p>{data.content}</p>
        </body>
    </html>
    """
    
pdf_byes = b""