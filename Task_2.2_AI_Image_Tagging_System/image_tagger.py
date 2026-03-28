import os
import glob
import base64
import json
import asyncio
from openai import AsyncOpenAI
import openai
from dotenv import load_dotenv

load_dotenv()

async def encode_image_base64(filepath: str) -> str:
    """Reads the image file from disk and encodes it natively to base64."""
    with open(filepath, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

async def analyze_image(client: AsyncOpenAI, filepath: str) -> dict:
    """Passes the image base64 bytes to GPT-4o Vision API and returns strictly formatted JSON."""
    filename = os.path.basename(filepath)
    ext = os.path.splitext(filename)[1].lower()
    

    valid_extensions = {".png", ".jpeg", ".jpg", ".webp", ".gif"}
    
    if ext not in valid_extensions:
        print(f"Skipping {filename} - Error: Unsupported image format '{ext}'")
        return None

    try:
        base64_image = await encode_image_base64(filepath)
        
     
        mime_type = f"image/{ext.replace('.', '')}"
        if mime_type == "image/jpg":
            mime_type = "image/jpeg"
            
        print(f"Processing image: {filename}...")
        
        
        response = await client.chat.completions.create(
            model="gpt-4o-mini", 
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text", 
                            "text": (
                                "Analyze this advertising image. You must return your response cleanly as a JSON object with strictly these exact keys:\n"
                                f" - 'filename': Must be exactly the string '{filename}'\n"
                                " - 'alt_text': A highly descriptive alt text for visually impaired readers.\n"
                                " - 'tags': An array (list) of short content tags and keywords found in the image.\n"
                                " - 'brand_safety_score': An integer score from 1 to 10 (10 being totally safe and professional for all brands, 1 being highly controversial, inappropriate or unsafe).\n"
                                " - 'use_cases': An array (list) of 2 to 4 suggested advertising campaign use cases or placements for this specific image style."
                            )
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{mime_type};base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            response_format={"type": "json_object"},
            max_tokens=500
        )
        

        result_content = response.choices[0].message.content
        result_json = json.loads(result_content)
        
        result_json["filename"] = filename
        return result_json

    except Exception as e:
        print(f"FAILED processing {filename}: Exception ({str(e)})")
        return None

async def main():
    try:
        client = AsyncOpenAI()
    except openai.OpenAIError:
        print("ERROR: Missing OPENAI_API_KEY environment variable. Have you set up your .env file?")
        return

    images_dir = "images"
    if not os.path.exists(images_dir):
        print(f"FATAL: The directory '{images_dir}' was not found. Please create it and add test images.")
        return
        

    files = glob.glob(os.path.join(images_dir, "*"))
    
    if not files:
        print(f"WARNING: No files found inside the '{images_dir}' folder to process.")
        return

    print(f"Found {len(files)} files to examine in batch context...")
    
    final_output = []
    for f in files:
        if os.path.isfile(f):
            res = await analyze_image(client, f)
            if res is not None:
                final_output.append(res)
    
    
    if len(final_output) == 0:
        print("\nNo tags output were successfully generated.")
        return
        
    output_filename = "tags_output.json"
    
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=4)
        
    print(f"\n✅ Batch Processing Complete! Successfully saved rich structured tag data for {len(final_output)} images seamlessly into '{output_filename}'.")

if __name__ == "__main__":
    asyncio.run(main())
