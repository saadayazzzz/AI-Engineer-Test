import os
import fitz  
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import AsyncOpenAI
import openai
from dotenv import load_dotenv
import json


load_dotenv()


app = FastAPI(
    title="AI Campaign Brief Analyzer",
    description="Analyzes marketing campaign briefs to extract structured insights including audience, messages, tone, channels, and risks.",
    version="1.0"
)

try:
    client = AsyncOpenAI()
except openai.OpenAIError:
    client = None

class BriefRequest(BaseModel):
    brief_text: str
    stream: bool = False

SYSTEM_PROMPT = """You are an expert Marketing Strategist. Analyze the following campaign brief.
Provide a strictly structured JSON object output with the following schema:
{
  "audience": "Detailed description of the target audience persona",
  "key_messages": ["Message 1", "Message 2", "Message 3"],
  "tone": "Description of the brand tone of voice to be used",
  "channels": ["Channel 1", "Channel 2"],
  "risks": ["Risk flag 1", "Risk flag 2"]
}
If any information is missing, infer the most logical parameters based on context, or explicitly state 'Not specified in brief'.
"""

async def generate_analysis(brief_text: str, stream: bool = False):
    """
    Core function that talks to OpenAI to generate the structured campaign analysis.
    Supports both standard JSON delivery and SSE streaming.
    """
    if client is None:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY is missing. Please set it in your environment.")
    
    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Campaign Brief:\n\n{brief_text}"}
            ],
            response_format={"type": "json_object"},
            stream=stream
        )
        
        if stream:    
            async def event_generator():
                async for chunk in response:

                    delta_content = chunk.choices[0].delta.content
                    if delta_content is not None:
                        payload = json.dumps({"token": delta_content})
                        yield f"data: {payload}\n\n"
                
                yield "data: [DONE]\n\n"
                
            return StreamingResponse(event_generator(), media_type="text/event-stream")
        else:
            content = response.choices[0].message.content
            return json.loads(content)
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-brief")
async def analyze_brief(req: BriefRequest):
    """
    Accepts a clear text campaign brief and returns JSON analysis.
    Set `stream=True` in the request body to receive Server-Sent Events.
    """
    return await generate_analysis(req.brief_text, req.stream)

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...), stream: bool = Form(False)):
    """
    Accepts a PDF campaign brief, parses the text via PyMuPDF, and returns JSON analysis.
    Send `stream=True` as a form field to receive Server-Sent Events.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="File must be a valid PDF.")
    
    content = await file.read()
    text = ""
    
    try:
        pdf_document = fitz.open(stream=content, filetype="pdf")
        for page in pdf_document:
            text += page.get_text()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading PDF contents: {e}")
    
    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract any text from the provided PDF. It might be empty or scanned.")
    
    return await generate_analysis(text, stream)

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Campaign Brief Analyzer. Proceed to /docs for the Swagger UI."}
