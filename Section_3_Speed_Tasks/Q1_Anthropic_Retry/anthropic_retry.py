import os
import anthropic
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from dotenv import load_dotenv

# Load the keys from the .env file
load_dotenv()

@retry(
    stop=stop_after_attempt(3), # Retries up to 3 times
    wait=wait_exponential(multiplier=2, min=2, max=10), # Exponential backoff: 2s, 4s, 8s...
    retry=retry_if_exception_type(anthropic.RateLimitError), # Specifically target Rate Limit Errors
    reraise=True # Bubble up the exception if it still fails after 3 tries
)
def generate_copy_with_anthropic(prompt: str, api_key: str = None) -> str:
    """
    Calls the Anthropic API (Claude 3) to generate copy.
    Safely catches RateLimitErrors and retries up to 3 times transparently.
    """
    # Initialize the Anthropic client
    client = anthropic.Anthropic(
        api_key=api_key or os.environ.get("ANTHROPIC_API_KEY")
    )

    print("Sending request to Anthropic API...")
    
    response = client.messages.create(
        model="claude-3-5-sonnet-latest",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.content[0].text

if __name__ == "__main__":
    # Example usage:
    # Requires ANTHROPIC_API_KEY set in environment variables.
    try:
        result = generate_copy_with_anthropic("Write a 2-sentence hook for a sustainable shoe brand.")
        print(f"\nResponse:\n{result}")
    except Exception as e:
        print(f"Failed to generate copy: {e}")
