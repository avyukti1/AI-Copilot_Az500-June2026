# Demo: Architecture Diagram to Technical Manual

## Architecture Input
```mermaid
flowchart LR
    User[Web User] --> FrontDoor[Azure Front Door]
    FrontDoor --> App[App Service API]
    App --> Redis[Azure Cache for Redis]
    App --> SQL[(Azure SQL)]
    App --> Queue[Service Bus Queue]
    Queue --> Worker[Container App Worker]
    Worker --> Blob[Storage Account]
    App --> Monitor[Azure Monitor]
    Worker --> Monitor
```

## Prompt
```text
Act as a senior technical writer for cloud engineering teams.
Generate a technical manual from the architecture diagram.

Audience: support engineers and new backend developers.
Tone: precise, operational, and concise.

Include:
1. System overview.
2. Component responsibilities.
3. Request lifecycle.
4. Failure modes and troubleshooting.
5. Deployment checklist.
6. Security notes.
7. Monitoring signals.
8. Runbook for queue backlog.

Return Markdown with clear headings.
```

