# Project Seal Skill

Craft adversarial multi-constraint search prompts with golden trajectories that defeat AI web-search models.

## What Is This?

Project Seal is a skill for writing challenging search questions that can't be answered from memory and require digging across multiple sources on the web. Every question has one short, verifiable answer, and should stump even a strong AI model that's allowed to search.

## Installation

### Global (Antigravity CLI / Claude Code)

Copy or symlink the `project-seal/` folder into your global skills directory:

```
~/.gemini/antigravity-cli/skills/project-seal/
```

### Repository-local

Place the `project-seal/` folder at the root of your project.

## Usage

Invoke the skill when you need to:

- Write a multi-constraint search question (70–150 words) requiring 3+ sources
- Build a golden trajectory with step-by-step URL-backed reasoning
- Self-evaluate against the 8-rule scoring rubric
- Investigate where a model's response diverged from the correct trajectory

## File Structure

```
project-seal/
├── SKILL.md                          # Core instructions and workflow
├── README.md                         # This file
└── references/
    ├── golden-trajectory-guide.md    # Full GT format, worked examples, rejection criteria
    └── evaluation-rubric.md          # Detailed 8-rule scoring rubric
```

## Key Principles

1. **One answer only** — no reasonable alternative.
2. **No shortcuts** — the question doesn't hint at or leak the answer.
3. **Self-contained** — no external references or attachments.
4. **Specific** — the constraints point to exactly one entity.
5. **Factual** — every claim in the question is true.
6. **Verifiable** — the answer holds up against primary sources.

## Quick Reference

| Component | Requirement |
|-----------|------------|
| Prompt length | 70–150 words |
| Sources needed | 3+ distinct |
| Answer format | Single short entity (name, place, date, number) |
| GT steps | Search → Fetch → Verify → Filter (repeat) |
| Evaluation | All 8 rules must pass |
