# AgenticOS Architecture

## Overview

AgenticOS is designed as a Claude-inspired enterprise agent system with a deterministic reasoning pipeline, safety controls, and tool orchestration.

## Core architecture

### ClaudeTransformerArchitecture

Defines the transformer specifications for three agent tiers:
- `agenticos-think` — Claude Opus parity
- `agenticos-flash` — Claude Sonnet parity
- `agenticos-basic` — Claude Haiku parity

### Reasoning engine

- Chain-of-thought reasoning
- Self-consistency verification
- Tree-of-thought exploration
- Verification loops for factual and safety review

### Safety fabric

- Constitutional AI system
- Multi-layer input/output safety checks
- Runtime jailbreak and prompt injection monitoring
- Bias, toxicity, and compliance filters

## Agent tiers

### `agenticos-think`

- Best for complex reasoning, research, and long-form analysis
- Highest safety and verification level
- Largest context window and deepest reasoning

### `agenticos-flash`

- Balanced performance and versatility
- Good for everyday business tasks, code review, and content generation

### `agenticos-basic`

- Fast response agent for short tasks, summarization, and routing
- Ideal for real-time and moderation workflows

## Component graph

```mermaid
flowchart LR
  A[User Input] --> B[Query Understanding]
  B --> C[Safety Input Check]
  C --> D[Reasoning Engine]
  D --> E[Tool Orchestrator]
  E --> F[Response Planner]
  F --> G[Output Safety Check]
  G --> H[Quality Assurance]
  H --> I[Final Response]
```

## Memory and helpers

AgenticOS supports:
- contextual memory recall
- helper agent reuse
- dynamic helper fallback
- audit-friendly memory storage

Memory is stored by `AgenticOSMemoryStore`, and helper selection is orchestrated by `AgenticOSAgentHelperRegistry`.
