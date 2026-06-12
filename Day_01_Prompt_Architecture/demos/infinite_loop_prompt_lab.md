# Demo: The Infinite Loop

## Scenario
You are designing a high-availability order processing service. The initial stakeholder request is vague:

> Build a reliable order system that handles payments, inventory, notifications, and reports.

## Iteration 1: Clarify the Task
```text
Act as a principal software architect.
Turn the following vague requirement into 10 clarification questions.
Group questions by reliability, security, scalability, integrations, and data.
Requirement: Build a reliable order system that handles payments, inventory, notifications, and reports.
```

## Iteration 2: Add Context
```text
Context:
- Peak load: 2,000 orders/minute during campaigns.
- Payment provider: Stripe.
- Inventory system: legacy SQL Server database.
- Notifications: email and Teams.
- Compliance: customer PII must stay inside tenant-approved systems.

Using this context, draft a one-page system requirement document.
Return sections: Objectives, Functional Scope, Non-Functional Requirements, Risks, Open Questions.
```

## Iteration 3: Add Constraints
```text
Revise the requirement document with these constraints:
- Must run on Azure.
- Recovery point objective: 5 minutes.
- Recovery time objective: 30 minutes.
- No public LLM use for customer data.
- Must include observability.

Output as a Markdown table with requirement id, requirement, priority, acceptance criteria.
```

## Iteration 4: Improve Output Format
```text
Convert the requirements table into:
1. Mermaid architecture diagram.
2. Backlog with 8 user stories.
3. Risk register with probability, impact, mitigation.
Keep wording concise and engineering-ready.
```

## Trainer Notes
Ask learners to compare each iteration. The key teaching point is that prompt quality improves when the engineer progressively adds context, constraints, and desired output structure.

