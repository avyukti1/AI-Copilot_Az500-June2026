# Automation Demo: High Priority Email to Teams Summary

## Flow Design
```mermaid
flowchart LR
    A[New Outlook Email] --> B{Importance = High?}
    B -- No --> C[End]
    B -- Yes --> D[Get Email Body]
    D --> E[Summarize with Copilot]
    E --> F[Create Teams Channel Post]
    F --> G[Assign Follow-up Owner]
```

## Copilot Summarization Prompt
```text
Summarize this high-priority engineering email.
Return:
- Incident or request type.
- Impact.
- Requested action.
- Deadline.
- Suggested owner.
- Risks if ignored.
```

## Teams Message Template
```text
High Priority Engineering Alert

Summary:
{copilot_summary}

Owner:
{owner}

Next Action:
{next_action}
```

