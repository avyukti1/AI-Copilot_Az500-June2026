# Industry Project: The Research Bot

## Goal
Use Edge Copilot or Microsoft 365 Copilot to create a competitive analysis of:
- AWS RDS
- Google Cloud SQL
- Azure SQL Database

## Prompt
```text
Act as a cloud database solution architect.
Research AWS RDS, Google Cloud SQL, and Azure SQL Database.
Compare them for a regulated engineering organization.

Return:
1. Executive summary.
2. Feature comparison table.
3. Security and compliance considerations.
4. HA/DR options.
5. Pricing model comparison.
6. Recommendation for a .NET and SQL Server-heavy enterprise.

Use current vendor documentation where possible and include source links.
Flag any claim that needs verification before a production decision.
```

## Deliverable
Create `cloud-db-comparison.md` with a recommendation and a decision matrix.

## Evaluation Criteria
- Uses source-backed reasoning.
- Separates facts from assumptions.
- Mentions security, backup, migration, operational fit, and cost.
- Avoids pasting sensitive internal architecture details into public tools.

