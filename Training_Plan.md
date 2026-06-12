# 5-Day AI-Powered Engineering Boot Camp

Duration: 5 days / 40 hours  
Audience: Engineering teams, architects, SREs, DevOps, technical leads  
Format: 80% hands-on / 20% concept  
Theme: From prompt engineering to architectural automation and capstone delivery

## Training Architecture

```mermaid
flowchart LR
    D1[Day 1: Prompt Architecture] --> D2[Day 2: Documentation Automation]
    D2 --> D3[Day 3: Data-Driven Engineering]
    D3 --> D4[Day 4: Project & Architecture Automation]
    D4 --> D5[Day 5: Integration & Capstone]

    D1 --> P[Prompt Discipline]
    D2 --> W[Technical Writing]
    D3 --> A[Analysis]
    D4 --> S[System Design]
    D5 --> C[Shipping Outcome]
```

## Core Operating Model

```mermaid
flowchart TB
    Input[Raw Engineering Input] --> Prompt[Structured Prompt]
    Prompt --> Copilot[Copilot / AI Assistant]
    Copilot --> Draft[Generated Draft]
    Draft --> Review[Engineer Review]
    Review --> Output[Approved Artifact]
    Review --> Refine[Refine Prompt]
    Refine --> Copilot
```

## Day-Wise TOC

| Day | Focus | Concept 20% | Hands-on 80% | Folder |
|---|---|---|---|---|
| Day 1 | Prompt architecture, research, security | LLM orchestration, tenant boundaries, protected vs public AI | Prompt framework, infinite loop, legacy script explanation, research bot | `Day_01_Prompt_Architecture` |
| Day 2 | Automated documentation | Structured data to prose, tone control | PRD/TDD prompts, architecture manual, meeting minutes, API docs | `Day_02_Documentation_Engine` |
| Day 3 | Data-driven engineering | Natural language to Excel/DAX/Python, pattern recognition | Telemetry analysis, dashboards, billing optimization, Apache logs | `Day_03_Data_Driven_Engineering` |
| Day 4 | AI-led project management and architecture | Strategic planning, visualization, knowledge management | Voice-to-slide, ADRs, stakeholder pitch, sprint architect | `Day_04_AI_Project_Architecture` |
| Day 5 | Integration, automation, capstone | Agentic workflows, Power Automate chaining | Handbook bot, email-to-Teams flow, zero-to-shipped capstone | `Day_05_Integration_Capstone` |

## Day 1: The Modern Engineer's Tooling & Prompt Architecture

### Focus
Precision, security, and architectural foundations.

### Modules
- The Prompt Engineering Framework: task, context, constraints, output format.
- Copilot in Windows and Edge for documentation research and README summarization.
- Security-first AI usage: tenant boundaries, protected modes, public LLM risks.

### Hands-On Demos
- The Infinite Loop: iterative prompting to refine a complex system requirement.
- Legacy code explanation: explain a Python script in executive, engineer, and implementation-review levels.
- Case study: preventing data leakage with protected AI tools.

### Industry Project
The Research Bot: compare AWS RDS, GCP Cloud SQL, and Azure SQL for a regulated engineering organization.

### Files
- `Day_01_Prompt_Architecture/demos/infinite_loop_prompt_lab.md`
- `Day_01_Prompt_Architecture/demos/legacy_billing_processor.py`
- `Day_01_Prompt_Architecture/demos/legacy_code_explanation_prompts.md`
- `Day_01_Prompt_Architecture/projects/research_bot_competitive_analysis.md`

## Day 2: Automated Documentation & Technical Writing

### Focus
Eliminating documentation debt.

### Modules
- Word for engineers: PRDs and TDDs.
- Outlook for lead engineers: production outage email triage.
- Consistency, tone, and audience control.

### Hands-On Demos
- Generate a technical manual from a high-level architecture diagram.
- Convert messy Teams chat into formal meeting minutes with Jira-style tasks.
- Summarize an outage email storm into a blameless post-mortem.

### Industry Project
The Documentation Engine: generate Markdown API documentation from a raw JSON schema.

### Files
- `Day_02_Documentation_Engine/demos/architecture_to_manual_prompt.md`
- `Day_02_Documentation_Engine/demos/teams_transcript_raw.txt`
- `Day_02_Documentation_Engine/projects/user_api_schema.json`
- `Day_02_Documentation_Engine/projects/generate_api_docs.py`

## Day 3: Data-Driven Engineering

### Focus
Log analysis, telemetry, and performance optimization.

### Modules
- Natural language to Excel formulas, XLOOKUP, PivotTables, and DAX-style logic.
- Python in Excel concepts for statistical load-test analysis.
- Pattern recognition in large telemetry exports.

### Hands-On Demos
- Identify a 0.5% latency spike in a 50,000-row telemetry CSV.
- Auto-generate a performance dashboard from raw CSV data.
- Analyze billing exports for zombie resources.

### Industry Project
The Log Analyst: parse Apache access logs and identify top 404 sources.

### Files
- `Day_03_Data_Driven_Engineering/demos/generate_telemetry.py`
- `Day_03_Data_Driven_Engineering/demos/analyze_telemetry.py`
- `Day_03_Data_Driven_Engineering/projects/apache_log_analyzer.py`
- `Day_03_Data_Driven_Engineering/data/sample_apache_access.log`

## Day 4: AI-Led Project Management & Architecture

### Focus
System design and sprint efficiency.

### Modules
- PowerPoint for architects: technical document to board-ready architecture review.
- Whiteboard and Loop for VPC layouts, sprint planning, and ADR tracking.
- Stakeholder simplification without losing technical accuracy.

### Hands-On Demos
- Voice-to-slide: turn a spoken microservices description into a slide outline.
- Use ADR templates to track real-time architecture decisions.
- Simplify a Kubernetes migration for a non-technical CEO.

### Industry Project
The Sprint Architect: create a two-week sprint plan, daily standup templates, and a risk matrix.

### Files
- `Day_04_AI_Project_Architecture/demos/voice_to_slide_prompt.md`
- `Day_04_AI_Project_Architecture/demos/kubernetes_migration_stakeholder_pitch.md`
- `Day_04_AI_Project_Architecture/templates/adr_template.md`
- `Day_04_AI_Project_Architecture/projects/sprint_architect_plan.md`

## Day 5: Integration, Automation & Capstone

### Focus
Power Automate, Copilot, and final certification challenge.

### Modules
- The agentic future: chaining tools, prompts, and workflow actions.
- Copilot Studio mini: designing a basic Engineer's Handbook bot.
- Automation: high-priority email summarization and Teams notification.

### Capstone Project
The Zero-to-Shipped Challenge.

Participants receive a broken project folder containing:
- A buggy script.
- A messy log file.
- A vague client email.

They must use Copilot to:
- Fix the code.
- Analyze logs for errors.
- Draft a technical manual.
- Build a final client presentation.

### Files
- `Day_05_Integration_Capstone/demos/engineers_handbook_bot.md`
- `Day_05_Integration_Capstone/automation/high_priority_email_flow.md`
- `Day_05_Integration_Capstone/capstone_broken_project`

## Capstone Evaluation

| Area | Weight | Evidence |
|---|---:|---|
| Code repair | 30% | Correct fixed script, handles types, calculation, output |
| Log analysis | 25% | Timeline, root cause, impact, corrective actions |
| Technical documentation | 20% | Clear manual, inputs/outputs, runbook, validation |
| Client presentation | 15% | Leadership-ready, concise, non-technical |
| AI usage discipline | 10% | Structured prompts, safety awareness, human review |

## Security & Privacy Rules for the Boot Camp

```mermaid
flowchart TD
    Data[Engineering Data] --> Classify{Contains secrets, PII, customer data, or private architecture?}
    Classify -- Yes --> Protected[Use approved tenant-protected Copilot tools]
    Classify -- No --> Public[Public research may be acceptable]
    Protected --> Redact[Redact unnecessary sensitive details]
    Public --> Cite[Use source links and verify claims]
    Redact --> Review[Human engineering review]
    Cite --> Review
```

## Recommended Daily Pattern

| Block | Duration | Purpose |
|---|---:|---|
| Concept framing | 45 min | Introduce key mental model |
| Guided demo | 75 min | Trainer-led workflow |
| Lab 1 | 75 min | Individual or pair practice |
| Lab 2 | 75 min | Applied engineering scenario |
| Industry project | 120 min | Team deliverable |
| Review | 30 min | Debrief, rubric, lessons learned |

## Trainer Setup Checklist

- Microsoft 365 Copilot or equivalent AI assistant access.
- Edge browser with Copilot available for research demos.
- Python 3.10+ for local scripts.
- Excel or spreadsheet tool for CSV analysis.
- Markdown viewer or VS Code.
- Teams/Loop/PowerPoint access where available.

## Participant Deliverables

By the end of the boot camp, each participant should have:
- A reusable prompt framework.
- A cloud database competitive analysis.
- A generated API documentation suite.
- A telemetry analysis summary.
- A sprint plan with ADRs and risk matrix.
- A completed capstone package.

