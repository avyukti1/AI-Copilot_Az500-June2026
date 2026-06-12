# Demo: Voice-to-Slide

## Spoken Input
```text
We have a frontend SPA calling an API gateway. The gateway routes to order, payment, and inventory microservices. Payments publish events to Service Bus. Inventory listens and reserves stock. Order service stores state in Azure SQL. We need high availability, clear rollback, and observability across all services.
```

## Prompt
```text
Convert this spoken architecture description into a 7-slide technical presentation.

Audience: senior engineers and architecture review board.
Return:
1. Slide title.
2. 3-5 bullets per slide.
3. Suggested visual for each slide.
4. Speaker notes.

Keep the language concrete and review-ready.
```

