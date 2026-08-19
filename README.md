# Agentic Online Shop

Multi-agent system for an **online shop**: order intake, catalog lookup, inventory checks, customer messaging, returns policy, shipping updates, risk flags, and human approval gates.

## Quick start

```bash
cd agentic_online_shop
python3 run_case.py --case ORD-5001 --offline
```

Live:

```bash
export ANTHROPIC_API_KEY=sk-...
python3 run_case.py --case ORD-5001 --live
```

## Agents

| Agent | Role |
|-------|------|
| Concierge | Understand customer request / order case |
| Catalog | Find products, variants, prices |
| Inventory | Availability and substitute suggestions |
| Order desk | Order status, payment, fulfillment summary |
| Returns | Returns/refund eligibility from policy |
| Risk | Basic fraud/abuse risk notes (heuristic) |
| Messenger | Customer-facing reply draft |
| QA | Policy + quality check before send |

## Human gate

Customer messages are **not sent** unless you pass `--ship`.
