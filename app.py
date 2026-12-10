"""TriageMinion - issue-triage agent for Cortensor Hackathon #5.

Uses the OpenMinion Python SDK (agent.create / agent.run) when a model
provider is configured. A deterministic local classifier keeps the same
workflow runnable for demos and tests without a model key, and the output
labels which mode produced the result.
"""
import argparse, json, os

LABELS = {
    "bug": ["crash", "error", "broken", "fails", "exception"],
    "feature": ["add", "support", "request", "would like"],
    "docs": ["documentation", "readme", "typo", "example"],
    "question": ["how", "why", "can i", "?"] ,
}

def local_triage(title: str, body: str) -> dict:
    text = (title + " " + body).lower()
    scores = {k: sum(w in text for w in words) for k, words in LABELS.items()}
    label = max(scores, key=scores.get) if max(scores.values()) else "question"
    priority = "high" if any(w in text for w in ["crash", "security", "data loss"]) else "normal"
    return {"label": label, "priority": priority, "scores": scores, "mode": "local-fallback"}

def openminion_triage(title: str, body: str) -> dict:
    from openminion import agent
    triager = agent.create(
        name="TriageMinion",
        model=os.environ.get("OPENMINION_MODEL", "gpt-5.4"),
        instructions="Classify the GitHub issue. Reply with label, priority, and a one-line reason.",
    )
    result = triager.run(f"Title: {title}\n\n{body}")
    return {"label": "model", "priority": "normal", "summary": str(result), "mode": "openminion"}

def main() -> None:
    p = argparse.ArgumentParser(description="TriageMinion issue triage")
    p.add_argument("--title", default="App crashes on startup")
    p.add_argument("--body", default="It throws an exception and fails to load.")
    p.add_argument("--openminion", action="store_true", help="run through the OpenMinion SDK")
    a = p.parse_args()
    out = openminion_triage(a.title, a.body) if a.openminion else local_triage(a.title, a.body)
    print(json.dumps({"product": "TriageMinion", "title": a.title, **out}, indent=2))

if __name__ == "__main__":
    main()
