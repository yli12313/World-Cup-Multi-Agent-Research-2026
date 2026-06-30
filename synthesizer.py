import anthropic

SYNTH_MODEL = "claude-opus-4-8"

def write_report(client: anthropic.Anthropic, briefs: dict, today: str) -> str:
    # Stitch the five briefs into one document the lead can read.
    combined = "\n\n".join(f"## {name}\n{brief}" for name, brief in briefs.items())

    resp = client.messages.create(
        model=SYNTH_MODEL,
        max_tokens=8000,
        thinking={"type": "adaptive"},   # lets the lead cross-check picks for consistency
        system=(
            "You are the lead editor compiling five researchers' briefs into one "
            "clear, well-structured 2026 FIFA World Cup predictions report in Markdown."
        ),
        messages=[{"role": "user", "content": (
            f"Today is {today}. Here are the five award briefs:\n\n{combined}\n\n"
            "Write a polished Markdown report with: a short intro, one section per award "
            "(predicted winner, confidence, reasoning, and alternatives), and a closing "
            "summary table of all five picks. Keep it tight and readable."
        )}],
    )
    return "".join(b.text for b in resp.content if b.type == "text")
