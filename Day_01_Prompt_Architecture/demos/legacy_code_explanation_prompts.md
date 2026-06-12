# Demo: Explain Legacy Code in 3 Levels

Use `legacy_billing_processor.py` as the target code.

## Prompt 1: Executive Explanation
```text
Explain this Python script for a non-technical engineering manager.
Focus on business purpose, inputs, outputs, and operational risks.
Keep it under 200 words.
```

## Prompt 2: Engineer Explanation
```text
Explain this script for a backend engineer who may need to maintain it.
Cover control flow, data transformations, edge cases, and dependencies.
Include a short table of functions and responsibilities.
```

## Prompt 3: Implementation Review
```text
Review this script for production readiness.
Find bugs, reliability risks, security concerns, and missing tests.
Return findings ordered by severity with exact code references.
```

## Extension
Ask Copilot to refactor the script to support empty input files, configurable tax rates, and structured logging.

