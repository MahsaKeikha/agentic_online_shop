# F05 | Agentic Online Shop

A reference implementation of a governed multi-agent system for online-shop operations. The repository demonstrates how specialized agents can collaborate across customer request interpretation, catalog lookup, inventory checks, order review, returns policy, risk screening, message drafting, QA, and a final human send gate.

This repository is part of the Agentic AI Library and is intended for education, engineering practice, architecture study, commerce-workflow prototyping, and adaptation into larger retail systems.

## What this system does

The workflow starts from an order or customer-service case and turns it into an auditable response package. Instead of combining product lookup, order interpretation, policy reasoning, risk review, and customer messaging into one step, the system assigns each responsibility to a dedicated agent.

A typical run can:

- understand the customer request and order context
- look up products, variants, and catalog information
- check inventory and possible substitutes
- summarize order, payment, and fulfillment context
- evaluate returns or refund eligibility against shop policy
- flag basic fraud or abuse risk indicators
- draft a customer-facing message
- perform a final policy and quality review
- stop before outbound communication until a human explicitly approves the message

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Concierge Agent | Understand the customer request and case context | concierge note |
| Catalog Agent | Locate products, variants, and relevant catalog information | catalog note |
| Inventory Agent | Check availability and possible alternatives | inventory note |
| Order Desk Agent | Summarize order status, payment, and fulfillment information | order-desk note |
| Returns Agent | Apply the shop returns and refund policy to the case | returns note |
| Risk Agent | Surface basic fraud, abuse, or inconsistency indicators | risk note |
| Messenger Agent | Convert the reviewed case into customer-facing language | message draft |
| QA Agent | Check policy alignment, completeness, and response quality | QA report |

The design keeps commerce facts, policy interpretation, risk review, and customer communication separate so they can be tested and governed independently.

## End-to-end workflow

A typical case follows this sequence:

1. Concierge Agent interprets the request.
2. Catalog Agent gathers product facts.
3. Inventory Agent checks current availability context.
4. Order Desk Agent summarizes order and fulfillment status.
5. Returns Agent evaluates applicable return or refund rules.
6. Risk Agent flags suspicious or inconsistent case details.
7. Messenger Agent drafts the proposed customer response.
8. QA Agent performs the final pre-send review.
9. The workflow stops at the human send gate unless `--ship` is explicitly provided.

The architecture is intentionally preparation-first. It produces a reviewed communication package, not an autonomous commerce action.

## Repository structure

```text
agentic_online_shop/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_case.py
  agents/
    concierge_agent.py
    catalog_agent.py
    inventory_agent.py
    order_desk_agent.py
    returns_agent.py
    risk_agent.py
    messenger_agent.py
    qa_agent.py
  tools/
  checklists/
    send_gate.md
  examples/
    sample_shop/
      catalog/
      orders/
      notes/
      drafts/
      exports/
      shop_policy.md
```

## Quick start

Run the sample case in offline mode:

```bash
python3 run_case.py --case ORD-5001 --offline
```

Run with the configured live model client:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_case.py --case ORD-5001 --live
```

Offline mode is useful for studying orchestration, state transitions, and artifact generation without requiring an external model API.

## Inputs

Typical inputs include:

```text
Case or order identifier
Customer request
Order record
Product catalog
Inventory information
Shop policy
Returns and refund rules
Fulfillment context
Known risk indicators
```

The sample workspace under `examples/sample_shop/` provides catalog entries, an order case, shop policy, intermediate notes, a message draft, a QA report, and an approval marker.

## Outputs and artifact flow

Example artifacts include:

```text
notes/ORD-5001_concierge.md
notes/ORD-5001_catalog.md
notes/ORD-5001_inventory.md
notes/ORD-5001_order_desk.md
notes/ORD-5001_returns.md
notes/ORD-5001_risk.md
drafts/ORD-5001_message.md
exports/ORD-5001_qa_report.md
exports/ORD-5001_APPROVED_TO_SEND.txt
```

The approval file is a human-controlled release marker. The reference implementation does not independently send a message, issue a refund, change an order, capture payment, or alter inventory.

## Human send gate

The repository includes `checklists/send_gate.md` to separate message preparation from outbound action.

Before approving a response, the reviewer should confirm that product and order facts are correct, policy has been applied consistently, sensitive data is not exposed, unsupported promises are absent, risk flags have been addressed, and the proposed message accurately reflects what the business is authorized to do.

Passing `--ship` records human approval for the prepared message. It should not be interpreted as permission for unrelated financial, fulfillment, or account changes.

## Governance boundaries

A production adaptation should keep consequential commerce actions behind explicit authorization. The system should not autonomously:

- capture or refund payments
- modify customer accounts
- change order status
- release inventory
- authorize high-value returns
- waive policy requirements
- create binding commercial commitments
- send customer messages without the configured approval path

The multi-agent layer is best used for analysis, preparation, routing, and review.

## Failure handling

A well-governed implementation should stop or escalate when order data is incomplete, inventory state is uncertain, policy rules conflict, identity or fraud concerns are unresolved, or the requested action exceeds the system's authority.

Risk escalation is a valid workflow outcome. The system should not force every case into a customer response when the correct action is specialist review.

## How to use this repository as a reference

This repository is useful when designing retail or commerce agents that need more operational discipline than a single shopping assistant prompt.

Reusable patterns include:

- role separation between customer intent, catalog, inventory, policy, and risk
- structured intermediate case notes
- policy review before response generation is released
- independent QA
- explicit human approval before outbound communication
- offline execution for architecture and regression testing

## Extension points

A production implementation can add:

- Shopify, Magento, WooCommerce, or custom commerce connectors
- payment-provider integrations behind approval gates
- warehouse and inventory systems
- shipment tracking
- CRM and customer-history context
- promotion and pricing rules
- identity verification
- fraud-detection services
- return-merchandise authorization workflows
- structured order schemas
- multilingual messaging
- customer-preference memory
- audit logs and approval records

When extending the system, preserve the separation between information gathering, recommendation, and irreversible commerce actions.

## Evaluation strategy

Useful evaluation dimensions include:

- product and variant lookup accuracy
- inventory-answer accuracy
- order-status accuracy
- returns-policy correctness
- risk-flag precision and recall
- customer-message clarity
- unsupported commitment rate
- policy violation rate
- QA defect detection
- correct enforcement of the human send gate

## Appropriate use

Good uses include e-commerce workflow prototyping, customer-service architecture, retail operations education, internal commerce tooling, and multi-agent system research.

Do not rely on generated outputs as the sole authority for payments, refunds, fraud decisions, legal commitments, or other consequential customer actions.

## Design principle

The central design principle is that an online-shop case combines several distinct operational problems. Customer intent, product truth, inventory state, order state, policy, risk, and communication should not be treated as the same task. Separating those concerns into specialized agents creates clearer evidence paths, safer approval boundaries, and more testable commerce systems.
