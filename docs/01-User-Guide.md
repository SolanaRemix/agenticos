# AgenticOS Enterprise User Guide

## Introduction

AgenticOS provides enterprise users with a Claude-like conversational AI experience, safety-first output, and enterprise workflows for question answering, automation, and analysis.

## Getting started

### Run locally

1. Install Python and Node.js.
2. Install backend dependencies:
   ```bash
   cd backend
   npm install
   ```
3. Install frontend dependencies:
   ```bash
   cd frontend
   npm install
   ```
4. Start the backend:
   ```bash
   cd backend
   npm run dev
   ```
5. Start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```
6. Open `http://localhost:3000`.

### Use the app

- Choose a team assistant persona: `agenticos-think`, `agenticos-flash`, or `agenticos-basic`.
- Enter a prompt describing the task or question.
- Review the structured response and verification output.
- Use the safety analysis sections to confirm compliance.

## Enterprise workflows

### Research and analysis

- Ask `agenticos-think` for long-form analysis.
- Use `agenticos-flash` for business summaries and code reviews.
- Use `agenticos-basic` for ticket triage, logging, and quick data extraction.

### Security and compliance

- Enterprise responses undergo constitutional review.
- `AgenticOSSafetyClassifier` and `MultiLayerSafetyCheck` block, sanitize, or revise risky outputs.
- Use audit logs to trace prompt and response flows.

## Common tasks

### Generate release notes

Use the built-in helper agent or the `release_writer` helper in `src/AgenticOS_AgentHelpers.py`.

### Summarize long documents

Upload or paste content, then ask the system to summarize with `agenticos-flash`.

### Create technical documentation

Ask `agenticos-think` to produce structured enterprise documentation, including architecture, API, and compliance notes.
