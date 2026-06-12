# Case Study: Security First

## Situation
An engineering firm wanted to summarize architecture documents containing customer names, network ranges, and service account details.

## Risk
Engineers initially copied the document into a public chatbot. This created possible leakage of confidential customer and infrastructure data.

## Safer Approach
The firm moved the workflow to tenant-protected Copilot experiences and created rules:
- Do not paste secrets, private keys, passwords, or tokens into any AI assistant.
- Use approved tenant-protected tools for confidential business data.
- Redact customer identifiers before generating external-facing text.
- Treat generated output as a draft that needs engineering review.

## Discussion Questions
1. What information in your engineering workflow is never safe for public AI tools?
2. Which tasks can use public sources safely?
3. What approval path should exist before using AI-generated architecture recommendations?

