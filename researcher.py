import anthropic

RESEARCHER_MODEL = "claude-sonnet-4-6"

def research_award(client: anthropic.Anthropic, award: dict, today: str) -> str:
    system = (
        f"You are a football analyst researching the {award['name']} at the 2026 "
        f"FIFA World Cup. This award is given to: {award['awarded_for']}\n"
        "Use web search to gather current, sourced information, then give a confident, "
        "well-reasoned prediction. Cite the facts you rely on."
    )
    user = (
        f"Today is {today}. Research and predict the winner of the {award['name']}.\n"
        f"Focus on: {award['research_focus']}\n\n"
        "Return a short brief with: (1) your predicted winner, (2) a confidence level "
        "(low/medium/high), (3) 2-4 sentences of reasoning grounded in what you found, "
        "and (4) one or two plausible alternatives."
    )
    messages = [{"role": "user", "content": user}]
    tools = [{"type": "web_search_20260209", "name": "web_search"}]
    
    for _ in range(6):
        resp = client.messages.create(
            model=RESEARCHER_MODEL,
            max_tokens=8000,
            system=system,
            tools=tools,
            messages=messages,
        )
        print(f"  [{award['name']}] stop_reason = {resp.stop_reason}")
        if resp.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": resp.content})
            continue
        break

    return "".join(b.text for b in resp.content if b.type == "text")
