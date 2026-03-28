import os
import json
import openai
from openai import OpenAI
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

load_dotenv()

try:
    client = OpenAI()
except openai.OpenAIError:
    client = None

@retry(
    stop=stop_after_attempt(4),
    wait=wait_exponential(multiplier=2, min=2, max=10),
    retry=retry_if_exception_type((
        openai.RateLimitError, 
        openai.APIConnectionError, 
        openai.InternalServerError
    )),
    reraise=True
)
def generate_copy_with_retry(client: OpenAI, system_prompt: str, user_prompt: str, temperature: float) -> str:
    """
    Calls the OpenAI API to generate text, using tenacity for polite retries.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini", 
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
       
        temperature=temperature,
        response_format={ "type": "json_object" }
    )
    
    return response.choices[0].message.content

def get_copy_variations(brief: str) -> dict:
    """
    Accepts a product brief as input and returns exactly 3 variations of advertising copy
    in a structured JSON format.
    """
    system_prompt = (
        "You are an expert copywriter. The user will provide a product brief. "
        "Your task is to generate 3 distinct variations of advertising copy in JSON format.\n"
        "The JSON MUST follow this exact structure:\n"
        "{\n"
        '  "variation_1": {\n'
        '    "headline": "...",\n'
        '    "tagline": "...",\n'
        '    "body": "...",\n'
        '    "cta": "..."\n'
        "  },\n"
        '  "variation_2": { ... },\n'
        '  "variation_3": { ... }\n'
        "}\n"
        "Do not include any other text besides the valid, parseable JSON."
    )
    
    user_prompt = f"Product brief: {brief}"
    
    print("Calling OpenAI API to generate copy variations...")
    if client is None:
        raise ValueError("OpenAI client cannot be initialized because OPENAI_API_KEY is missing.")
    
    raw_json = generate_copy_with_retry(client, system_prompt, user_prompt, temperature=0.7)
    
    try:
        parsed_json = json.loads(raw_json)
        return parsed_json
    except json.JSONDecodeError as e:
        print("Failed to parse the API response as JSON.")
        print(f"Raw response: {raw_json}")
        raise e

if __name__ == "__main__":
    example_brief = "New luxury perfume for men, brand name: Noir, target: 30-45 year old professionals"
    print(f"Input Brief: '{example_brief}'\n")
    
    if not os.environ.get("OPENAI_API_KEY"):
        print("WARNING: OPENAI_API_KEY is not set. Please set it in a .env file or environment variable.")
    else:
        try:
            variations = get_copy_variations(example_brief)
            print("\nOutput Valid JSON:")
            print(json.dumps(variations, indent=2))
        except Exception as e:
            print(f"\nAn error occurred during API execution: {e}")
