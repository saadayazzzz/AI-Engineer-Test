# Q5: AI-Powered Ad Personalization Engine Architecture

This architecture outlines an enterprise-grade AI system designed for a major E-commerce client. The goal is to generate hyper-personalized ad creatives dynamically in real-time based on user behavior and intent.

## System Architecture Diagram

```mermaid
flowchart TD
    %% Define User Flow
    User([End User]) -->|Browses E-commerce Website| Frontend[Website/App Frontend]
    Frontend -->|Clicks / Views / Carts| CDPS[Customer Data Platform]

    %% Data Ingestion & Storage
    subgraph Data Layer
        CDPS -->|Stream Events| EventBus(Kafka / Kinesis Event Bus)
        EventBus --> FeatureStore[(Redis Feature Store)]
        EventBus --> DWH[(Data Warehouse)]
    end

    %% AI Generation Engine
    subgraph Ad Personalization Engine
        FeatureStore -->|User Vector & Preferences| Orchestrator{AI Orchestrator API}
        
        Orchestrator -->|1. Generate Copy| LLM[LLM / Claude-3 / GPT-4]
        Orchestrator -->|2. Generate Visuals| StableDiffusion[Stable Diffusion XL / MidJourney]
        
        LLM -->|Personalized Text| TemplateEngine[Dynamic Creative Optimization]
        StableDiffusion -->|Custom Image Assets| TemplateEngine
    end

    %% Delivery & Feedback
    subgraph Ad Delivery
        TemplateEngine -->|Render Final HTML5 Ad| AdServer[Ad Serving Network]
        AdServer -->|Display Ad| User
    end

    %% Closed Loop Learning
    AdServer -->|CTR / Conversion Metrics| EventBus
    DWH -->|Trains Reward Models| RLHF[Reinforcement Learning Component]
    RLHF -->|Updates Prompt Weights| Orchestrator
```

## Architecture Explanation (The "Why")

1. **Low-Latency Feature Store**: By streaming user clicks and cart abandons into a highly responsive `Redis` feature store via `Kafka`, the AI Orchestrator can pull the exact context of the user (e.g., "likes minimalist furniture, budget-conscious") within milliseconds.
2. **Multi-Modal Generation Pipeline**: The Orchestrator parallelizes requests:
   - **LLM (Text)**: Generates a tailored headline ("Upgrade your living room for less").
   - **Diffusion Model (Visual)**: Modifies standard product shots into environments the user prefers (e.g., rendering a sofa inside a minimalist, brightly lit room).
3. **Dynamic Creative Optimization (DCO)**: The `TemplateEngine` acts as the safety net and compiler, taking the raw AI text and generated image and fitting them into strict, brand-safe HTML5 constraints suitable for programmatic ad networks.
4. **Closed Loop RLHF**: The architecture actively learns. If a specific generated prompt permutation results in a higher Click-Through Rate (CTR), the Ad Server pipes those metrics back into the Data Warehouse. The reinforcement learning component automatically adjusts the temperature and prompting weights in the Orchestrator over time.
