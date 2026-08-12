# AI Tool Intake & Risk Review Process

A repeatable process — intake form → scoring rubric → decision
workflow — for evaluating new AI tools before (or after) they get
used inside a company. Built around the same fictional fintech as my
[`ai-risk-register`](https://github.com/CarreraChops/ai-risk-register)
project, and designed to plug directly into it: a tool flagged
repeatedly in usage-log review is exactly what should trigger an
intake review like the ones here.

## Why this exists

"Support a repeatable AI tool/model evaluation process (intake →
review → decision)" is a specific, common ask in AI/cyber risk job
postings. It's one thing to say you understand AI governance
conceptually — this is a worked version of the actual process,
including the scoring math and two real worked examples.

## Structure

```
ai-tool-intake-review/
├── templates/
│   ├── intake_form_template.md    # what a requester fills out
│   ├── scoring_rubric.md          # 5 weighted risk dimensions, tier thresholds
│   └── decision_workflow.md       # who does what, in what order
├── examples/
│   ├── example_intake_approved.md   # a Medium-tier tool, approved with conditions
│   └── example_intake_rejected.md   # a Critical-tier shadow tool, rejected
├── scripts/
│   └── risk_scorer.py             # computes composite score + tier from raw inputs
├── register/
│   ├── intake_scores.csv          # 6 sample tool intakes, pre-scored on 5 dimensions
│   └── reviewed_tools_register.csv  # generated output: score, tier, decision per tool
└── README.md
```

## How the scoring works

Each intake gets rated 1-5 on five dimensions (data sensitivity,
vendor maturity, transparency, business criticality, regulatory
exposure), weighted, and combined into a single composite score. That
score maps to a tier — Low, Medium, High, or Critical — which sets the
default review path: who needs to sign off, and what the likely
decision looks like. Full formula and reasoning in
`templates/scoring_rubric.md`.

## Running it

```bash
cd scripts
python3 risk_scorer.py
```

Reads `register/intake_scores.csv`, prints a summary table, and writes
the full scored register to `register/reviewed_tools_register.csv`.

Sample output:

```
Tool                            Score  Tier       Recommended path
------------------------------------------------------------------------------------------
InternalAI-Assist                1.90  Low        Approve. Standard periodic review (annual).
ExternalChatTool                 4.15  Critical   Default reject. Requires CISO/Compliance sign-off.
ExternalCodeAssistant            3.60  High       Escalate to Security + Legal review before approval.
CRM AI Add-on (Vendor X)         2.75  Medium     Approve with conditions (DLP + monitoring).
Fraud Detection API (Vendor Y)   3.65  High       Escalate to Security + Legal review before approval.
AI Meeting Notetaker             2.85  Medium     Approve with conditions (DLP + monitoring).
```

Note that `ExternalChatTool` scores Critical here — the same tool that
showed up repeatedly flagged for unapproved/PII usage in the log
review project. `examples/example_intake_rejected.md` walks through
exactly that case.

## What I'd add next

- A lightweight web form for the intake step instead of a markdown
  template, so requesters don't need repo access
- LLM-assisted first-pass scoring from vendor security docs, reviewed
  and confirmed by an analyst rather than fully automated
- Integration with the log-review project so a repeated flag on an
  unapproved tool automatically opens a retroactive intake review

## About this project

Built as part of my transition into cybersecurity/AI risk work,
alongside the Google Cybersecurity Professional Certificate. Feedback
welcome.
