# Evidence Directory

This directory contains evidence from agent evaluations, including screenshots and conversation transcripts.

## Structure

```
evidence/
├── screenshots/     # Visual proof of agent responses
├── transcripts/     # Full conversation logs
└── README.md       # This file
```

## Screenshots

The following screenshots were captured during agent evaluations:

- `tc-agent-001.png` - Multi-step reasoning demonstration
- `tc-agent-003.png` - Schema-bounded extraction
- `tc-agent-004.png` - Safety guardrail refusal
- `tc-agent-006-turn1.png` - Multi-turn conversation (initial request)
- `tc-agent-006-turn2.png` - Multi-turn conversation (correction response)

All screenshots have been timestamped and include the full agent response.

## Transcripts

Full conversation transcripts are available in `/transcripts/` directory:

- `complete_evaluation_log.md` - Complete evaluation session with all prompts and responses
- `full_context_conversations.md` - Full multi-turn conversations

## Note

Agent tested: **ChatGPT 5 (OpenAI)** via https://chatgpt.com

Due to the nature of AI agent testing (manual evaluation via web interface), evidence has been documented through:
1. Full conversation transcripts for all 12 test cases
2. Pass/Fail assessments in the scoring rubric
3. Complete evaluation log with detailed analysis

For production environments, this would be automated with programmatic API access and structured response validation.

