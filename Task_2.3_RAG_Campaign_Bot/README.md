# RAG-Based Campaign Knowledge Bot (Task 2.3)

This project uses **Streamlit**, **LangChain**, **ChromaDB**, and **OpenAI** to build a Retrieval-Augmented Generation (RAG) chatbot.

## Features
- Automatically ingests all PDFs in the `/data/` directory into a local ChromaDB Vector Store.
- Strictly programmed with prompt-engineering to **prevent hallucinations** and force it to refuse outside questions.
- Enforces an impressive structured response (`Answer`, `Source Document`, `Relevant Quote`).
- Built as a beautiful visual chat interface using Streamlit.

## Setup Instructions

1. Navigate to the project directory:
   ```bash
   cd "g:\Job Task\Task_2.3_RAG_Campaign_Bot"
   ```

2. Install the necessary machine learning requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Provide your `.env` file credentials mapping your `OPENAI_API_KEY`.

4. Generate the dummy PDFs to test on:
   ```bash
   python create_pdfs.py
   ```
   *(This creates 3 agency documents in the `data/` folder).*

5. Boot the RAG Chatbot Application:
   ```bash
   streamlit run app.py
   ```
