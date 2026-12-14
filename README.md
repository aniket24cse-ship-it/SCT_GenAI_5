# SCT_GenAI_5 — Schema-Validated GenAI Brief & Action Plan Agent

Task 05 submission for the **SkillCraft Technology Generative AI Internship**.

## Overview
Built a Python GenAI agent using the **Google Gemini API (`google-genai`)** and **Pydantic** that turns a technical topic into a structured brief containing key insights, prioritized action items with concrete deliverables, evaluation criteria, and a conclusion.

## Key Features
- **Dynamic Model Discovery & Fallback:** Automatically lists Gemini models supporting `generateContent` with fallback options.
- **Strict Pydantic Validation:** Validates nested schemas (`ResearchPlan` and `ActionItem`) and exports `task05_output.json`.
- **Safe Credential Handling:** Uses environment variables (`GEMINI_API_KEY`) without hardcoding live secrets.

## Deliverables
- `task05_agent.py` — Main agent implementation.
- `task05_output.json` — Sample validated JSON output.
- `README.md` — Project overview and documentation.
