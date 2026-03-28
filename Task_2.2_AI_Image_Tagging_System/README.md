# AI Image Auto-Tagging System (Task 2.2)

This Python script batch-processes an entire folder of advertising imagery, passing standard Base64 encodings to Vision LLM APIs (GPT-4o Vision) to automatically infer complex metadata: Alternative Text, contextual tags, brand safety scoring, and marketing use cases.

## Features
- **Concurrent Processing**: Rapidly scans and evaluates multiple images concurrently using `asyncio` to reduce massive bottlenecks.
- **Robust Exception Guards**: Prevents code crashes. Unrecognized extensions log errors and skip silently.
- **Strict Format Enforcing**: Enforces precise output parameters mapping to a strict `JSON` object per image, accumulating neatly out to `tags_output.json`.

## Quick Start
1. `pip install -r requirements.txt`
2. Configure `.env` with your API Key
3. Put any commercial images in the `/images/` subfolder (5 test images are already generated!)
4. Execute `python image_tagger.py`
5. Read results from `tags_output.json`
