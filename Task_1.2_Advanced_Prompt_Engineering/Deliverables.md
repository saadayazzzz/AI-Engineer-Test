# Task 1.2 — Advanced Prompt Engineering Challenge

## Prompt 1: Social Media Post

Original Weak Prompt:
"Write a social media post for our new shoe brand."

Rewritten Advanced Prompt:

Act as a seasoned social media manager for an innovative, eco-friendly athletic shoe brand named 'StrideGreen'. Write an engaging Instagram post announcing our new flagship running shoe, the 'EcoRunner V1'. 

The tone should be energetic, inspiring, and environmentally conscious.

Requirements:
1. Start with a hook that grabs runners' attention.
2. Outline 3 key benefits of the shoe (sustainable materials, cloud-like cushioning, durability).
3. Include a clear Call To Action (CTA) directing them to the link in bio.
4. Use 3-5 relevant emojis and 4 targeted hashtags.


Techniques Used:
- Role Assignment: Giving the AI the persona of a 'seasoned social media manager' sets the professional context and expected marketing style.

- Context & Constraints: Providing specific details (brand name, product name, platform) and constraints (tone, length, formatting) grounds the response and prevents generic outputs.

- tructured Output Constraints: Explicitly listing requirements (hook, benefits, CTA, emojis) ensures all critical elements of a high-converting post are included.





## Prompt 2: Ad Copy Creativeness

Original Weak Prompt:
"Make our ad copy more creative."

Rewritten Advanced Prompt:

I am going to provide you with a piece of standard ad copy. I want you to rewrite it to be more creative and persuasive for our target audience of tech-savvy millennials. 

Please provide 3 distinct variations:
Variation A (Story-driven): Focus on the emotional journey and how the product solves a frustrating problem.
Variation B (Punchy & Witty): Use clever wordplay, a conversational tone, and keep it under 50 words.
Variation C (Benefit-focused): Highlight the top features as unique lifestyle benefits rather than technical specs.

Here is the original ad copy: [INSERT ORIGINAL COPY]


## Techniques Used:

- Target Audience Specification: Defining the audience allows the AI to adjust vocabulary, cultural references, and tone appropriately.

- Multi-shot Generation: Asking for 3 distinct variations forces the AI to explore different creative angles instead of settling for one generic response.

- Specific Creative Directives: Replacing the highly subjective word "creative" with concrete stylistic parameters (e.g., "clever wordplay," "emotional journey") gives the AI precise constraints to work within.



## Prompt 3: Campaign Summary

Original Weak Prompt:
"Summarize this campaign brief."

Rewritten Advanced Prompt:

You are an expert Marketing Strategist. Please read the following campaign brief and provide a structured executive summary.

Follow this exact format:
1. Core Objective: (1 sentence)
2. Target Audience Persona: (Bullet points)
3. Key Messages: (Top 3 takeaways)
4. Deliverables & Timeline: (Brief list)
5. Success Metrics (KPIs): (Bullet points)

Only extract information directly found in the brief. If any of the above sections are missing from the text, explicitly state "Information not provided in brief."

Campaign Brief:
[INSERT BRIEF HERE]


## Techniques Used:

- Role Assignment: Setting the persona to 'expert Marketing Strategist' ensures the summary prioritizes business value and uses professional industry terminology.

- Formatting Constraints: Enforcing a strict template prevents the AI from writing a dense, qualitative paragraph, making the output immediately scannable for executives.

- Hallucination Prevention: The instruction to "Only extract information directly found" and to state when information is missing is a crucial guardrail technique to stop the LLM from inventing absent details.
