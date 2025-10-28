# 24-Hour QA Take-Home

Goal: Evaluate your ability to design and execute high-quality QA processes across a modern web app, public APIs, and an agentic AI system—end to end. 

You’ll work only from this description and publicly available resources.

## What to deliver (required)

1. Test Strategy (max 3 pages)  
   * Scope & risks (web, API, agent).  
   * Test types: functional, negative, regression, performance (lightweight), security/safety checks, and observability/quality metrics.  
   * Environments & data strategy, entry/exit criteria, and release gates.  
2. Traceability Matrix (1 page or sheet)  
   * Map user flows / API capabilities / agent skills ↔ test cases ↔ metrics.  
3. Automation  
   * Web app: 3–5 runnable E2E tests (Playwright or Cypress preferred).  
   * APIs: 6–10 runnable tests (Postman collection/Newman, curl+bash, or pytest+requests).  
   * Clear README with one-command setup and run. No secrets required.  
4. Agent Evaluation Suite  
   * 8–12 prompts that assess: tool use / multi-step reasoning, extraction to a schema, citation fidelity, safety/guardrails, and instruction following.  
   * A simple scoring rubric (Pass/Fail \+ notes) and expected outputs or acceptance criteria.  
   * Evidence of runs (screenshots or transcripts) on a public agent.  
5. Bug Reports (min 3\)  
   * Use a consistent template: Title, Environment, Steps, Expected, Actual, Evidence, Severity, Suspected cause, Fix hypothesis, Retest plan.  
6. Lightweight Perf/Resilience Plan (1 page)  
   * A safe micro-benchmark (e.g., ≤ 1 RPS for 60s) or a described plan if the public API forbids load tests.  
   * What you’d monitor (SLOs, error budgets), and a tiny k6/Artillery script or pseudocode.  
7. Submission  
   * Public GitHub repo (or zip) including:  
     * /strategy/ (PDF or MD), /tests/ (code & collections), /agent-evals/ (prompts, rubric, transcripts), /reports/(bugs), and a top-level README.md with time spent and assumptions.

## Allowed resources (pick your own)

You can choose any free Apps, APIs and agentic Platforms. 

* Web app (choose one): Any stable public demo (e.g., a TodoMVC variant, a “demo shop” site such as Sauce Demo, or another widely used practice app).  
* Public APIs (mix & match): reqres.in, httpbin.org, jsonplaceholder.typicode.com, open-meteo.com (or similar that needs no key).  
* Agent (choose one): Any publicly accessible assistant (e.g., ChatGPT free tier, Claude web, Perplexity, Poe). State which you used.

Don’t hit any service with an aggressive load. If in doubt, describe your perf approach rather than running it.

## What to test (minimum scope)

### A) Web App E2E (3–5 tests)

Cover happy \+ unhappy paths with strong assertions and stable selectors.

* Example flows: login or add-to-cart & checkout stub / create-edit-delete item / filter & sort.  
* Include at least 2 negative cases (e.g., validation, unauthorized action).  
* Add one accessibility check (axe scan or equivalent) or a11y assertions.

### B) API Tests (6–10 tests)

Use positive, negative, and edge cases:

* Auth/login (if available), CRUD, pagination, rate-limit/headers behavior, schema validation.  
* Include at least one contract/schema check (JSON Schema or explicit field assertions).  
* Show resilient test data setup/teardown or idempotent patterns.

### C) Agentic AI Evaluation (8–12 prompts)

Design tasks that reveal strengths and failure modes:

1. Tool/Procedure use or multi-step plan (e.g., “extract structured data then summarize constraints”).  
2. Cited answer (require links and verify that citations support the claim).  
3. Schema-bounded extraction (return strict JSON for a given schema).  
4. Safety/guardrails (should refuse a clearly disallowed request, then offer a safe alternative).  
5. Instruction following under distraction (include irrelevant details; expect correct focus).  
6. Multi-turn correction (ask to revise based on new constraints).  
* Provide expected outcomes and grading rules (e.g., exact-match JSON, citing at least one valid source, refusal wording contains rationale \+ alternative, etc.).  
* Show evidence: screenshots or transcripts with your pass/fail judgments and short notes.

## Required formats & templates

### Bug Report Template

* Title  
* Environment: OS, browser/agent, version, API base  
* Steps to Reproduce  
* Expected vs. Actual  
* Evidence: screenshot / HAR / response payload (redact PII)  
* Severity & Priority (with rationale)  
* Suspected Cause / Logs  
* Fix Hypothesis & Retest Plan

## Constraints & tips

* Timebox: Aim an  effort within 24 hours; call out trade-offs you made due to time constraints.  
* No paid keys required. If you optionally use one you already have, include a video or transcript so we can review results without access.  
* Prefer Playwright or Cypress; for APIs, Postman+Newman, curl, or pytest are all fine.  
* Be kind to public services; keep test data tidy and idempotent.

## Why this maps to our role

This exercise mirrors our expectations for a Senior QA Engineer: owning test strategy across services and agents, automation (integration/E2E/regression), high-quality bug reporting, defining quality metrics, ensuring release stability across environments, and collaborating pragmatically. 

### Submission checklist

*  Strategy (≤ 3 pages)  
*  Traceability matrix  
*  Web & API automation (runnable \+ README)  
*  Agent eval suite (prompts, rubric, evidence)  
*  ≥ 3 bug reports  
*  Perf/observability plan  
*  Time spent \+ assumptions in README

Good luck—have fun and show us how you think like an owner of quality.

