# AI Campaign Brief Analyzer (Task 2.1)

This project provides a robust FastAPI-based web service that accepts campaign briefs (via text or PDF upload), processes them using advanced Generative AI architectures, and outputs highly structured strategic analyses.

## Features
- **POST `/analyze-brief`**: Submit plain text briefs as JSON.
- **POST `/upload-pdf`**: Upload PDF documents directly. `PyMuPDF` extracts the raw text natively.
- **SSE Streaming**: Pass `stream: true` to either endpoint to receive chunks via Server-Sent Events (SSE) immediately.
- **Structured JSON Engine**: Leverages strictly formatted prompt architectures to enforce consistent data modeling (Audience, Key messages, Tone, Channels, Risks).

## Setup instructions (Local environment)

1. **Navigate to Directory**
   ```bash
   cd "g:\Job Task\Task_2.1_Campaign_Brief_Analyzer"
   ```

2. **Install Python Requirements**
   ```bash
   pip install -r requirements.txt
   ```

3. **Provide API Key**
   Copy `.env.example` to `.env` and paste your actual OpenAI API Key.

4. **Boot Server**
   ```bash
   uvicorn main:app --reload
   ```
   *Your server will boot at `http://127.0.0.1:8000`*

5. **View Swagger UI**
   Visit `http://127.0.0.1:8000/docs` in your browser. FastAPI automatically manages clear UI interfaces to test uploading PDFs or streaming queries.

## Setup instructions (Docker)

If you prefer using Docker:
```bash
docker build -t campaign-analyzer .
docker run -p 8000:8000 --env OPENAI_API_KEY="your-api-key" campaign-analyzer
```
