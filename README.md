# World Cup Awards Predictor

A small multi-agent system that predicts the 2026 FIFA World Cup award winners. Five
researcher agents each research one award in parallel (with live web search), then a lead
editor agent stitches their findings into a single report, saved as Markdown and PDF.

It's a simple example of the **orchestrator + workers** pattern: fan out independent
agents, then fan the results back in.

## How it works

```
                      ┌──────────────────────────┐
                      │          main.py         │
                      │       ORCHESTRATOR       │
                      └────────────┬─────────────┘
                                   │  fan out  ·  ThreadPoolExecutor (5 workers)
   ┌───────────────┬───────────────┼───────────────┬───────────────┐
   ▼               ▼               ▼               ▼               ▼
┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐
│   Trophy  │ │  Golden   │ │  Golden   │ │   Golden  │ │  Young    │
│           │ │   Ball    │ │   Boot    │ │   Glove   │ │  Player   │
│ RESEARCHER│ │ RESEARCHER│ │ RESEARCHER│ │ RESEARCHER│ │ RESEARCHER│
└─────┬─────┘ └─────┬─────┘ └─────┬─────┘ └─────┬─────┘ └─────┬─────┘
      │             │             │             │             │
      │     claude-sonnet-4-6  +  web_search  (agentic loop)  │
      │             │             │             │             │
      └─────────────┴──────┐      │      ┌──────┴─────────────┘
                           ▼      ▼      ▼
                      ┌──────────────────────────┐
                      │      synthesizer.py      │  fan in · collect 5 briefs
                      │        LEAD EDITOR       │  claude-opus-4-8 + thinking
                      └────────────┬─────────────┘
                                   │
                                   ▼
                      ┌──────────────────────────┐
                      │          pdf.py          │
                      │  report.md + report.pdf  │
                      └──────────────────────────┘
```

- **`main.py`** submits one researcher per award to a `ThreadPoolExecutor`, so all five
  run at once, then collects the results.
- **`researcher.py`** is the worker: each gets an award-scoped prompt plus the `web_search`
  tool, runs an agentic loop, and returns a short brief (winner, confidence, reasoning).
- **`synthesizer.py`** is the lead editor: it cross-checks the five briefs on a stronger
  model (Opus + thinking) and writes one polished Markdown report.
- **`pdf.py`** renders the report to PDF.

The awards live in `awards.py` — add an entry there and you get a sixth researcher for free.

## Setup

```bash
pip install -r requirements.txt
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env
```

## Usage

```bash
python main.py
```

Produces `report.md` and `report.pdf`.
