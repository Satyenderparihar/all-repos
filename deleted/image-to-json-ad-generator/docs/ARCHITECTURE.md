# 🏛️ Architecture & System Blueprint

```mermaid
graph TD
    A[Raw Product / Scene Image] --> B[Vision-to-JSON LLM Extractor]
    B --> C[Master Blueprint JSON]
    
    C --> D[Camera & Angle Transformer]
    D --> D1[90° Lateral Profile Prompt]
    D --> D2[4-Angle Turnaround Sheet Prompt]
    D --> D3[45° Low-Angle Dynamic Hero Prompt]
    D --> D4[0° Knolling Flat Lay Prompt]
    
    C --> E[Direct-Response Ad Engine]
    E --> E1[Feed 4:5 Feature Callout Creative]
    E --> E2[Reel 9:16 3s Scroll-Stopper Video]
    E --> E3[Story Spec Comparison Banner]
    
    D1 --> F[Diffusion / Flow Image Generator]
    D2 --> F
    D3 --> F
    D4 --> F
    F --> G[Rendered Multi-Angle Assets]
    G --> H[Final Ad Campaign Package]
    E1 --> H
    E2 --> H
    E3 --> H
```
