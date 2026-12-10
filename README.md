# TriageMinion for Cortensor

TriageMinion is a small issue-triage agent built for Cortensor Hackathon #5 with the OpenMinion Python SDK. It takes a GitHub issue title and body and returns a label (bug, feature, docs, or question), a priority, and a short reason.

## OpenMinion workflow

With a model provider configured, TriageMinion creates an agent through the OpenMinion SDK:

```python
from openminion import agent
triager = agent.create(name="TriageMinion", model="gpt-5.4", instructions="...")
result = triager.run("Title: ...")
```

A deterministic local classifier keeps the identical workflow runnable for demos and tests without a model key. The output labels which mode produced the result (`openminion` or `local-fallback`).

## Run

```bash
python3 app.py --title "App crashes on startup" --body "It throws an exception"
python3 app.py --openminion --title "Add dark mode" --body "Feature request"
```

Install the SDK for model mode following the OpenMinion documentation: https://www.openminion.com/docs/getting-started/quickstart-programmatic/

## Building Blocks Tested

Agent creation, instructions, and a single repeatable run workflow. The local fallback made it easy to test the surrounding workflow before model access.

## What We Learned

A structured output schema from `agent.run` would make downstream automation simpler than parsing free text.

## Author

Rully Dwi Arta - X @Ayanokouji2222 - Telegram @rlyx1140
