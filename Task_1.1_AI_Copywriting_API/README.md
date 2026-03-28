# Task 1.1 AI Copywriting API

This project contains a Python script that calls the OpenAI API to generate advertising copy variations based on a brief. 

## Requirements
- Python 3.8+
- An OpenAI API Key

## Setup Instructions

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure your API Key**
   Copy `.env.example` to `.env` and insert your OpenAI key:
   ```bash
   cp .env.example .env
   # Edit .env and set your OPENAI_API_KEY
   ```

3. **Run the script**
   ```bash
   python copy_generator.py
   ```

## Implementation Details
- **System Prompt + User Prompt Structure**: Carefully organized to pass the brief as the user prompt, while instructing the LLM precisely what JSON schema to use in the system prompt.
- **Temperature Tuning**: Set to `0.7` inside the code with explanatory comments mapping it to the need for creativity paired with structural compliance.
- **API Rate Limits / Error Handling**: Implementation uses the robust `tenacity` library to provide exponential backoff retry logic if API rate limits (`429`) or server errors occur.
- **Valid JSON Output**: Built entirely using `response_format={ "type": "json_object" }` guaranteeing valid JSON structures return.
