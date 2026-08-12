# AI Tool Intake → Review → Decision Workflow

This describes the end-to-end process an AI tool request goes through,
from request to decision, and who's involved at each stage.

## 1. Intake

Requester submits `intake_form_template.md`. Analyst confirms it's
complete — incomplete forms get sent back before scoring starts.

**Owner:** Requester (submits) → Risk Analyst (validates completeness)

## 2. Triage

Analyst does a quick pass to sort obvious cases before full scoring:

- Already on the approved tool list? → Skip to register update, no
  full review needed.
- Clearly public-data-only, no vendor data retention concerns? →
  Fast-track scoring, likely Low tier.
- Touches customer PII, financial data, or is vendor-hosted with
  unclear data handling? → Full scoring required.

**Owner:** Risk Analyst

## 3. Scoring

Analyst scores the five dimensions in `scoring_rubric.md` based on the
intake form and any vendor documentation (security whitepaper, SOC 2
report, DPA). Composite score and tier are calculated using
`scripts/risk_scorer.py`.

**Owner:** Risk Analyst

## 4. Review (tier-dependent)

- **Low / Medium tier:** Risk Analyst makes the call directly.
- **High tier:** Analyst brings the scored intake to Security and
  Legal for joint review before a decision is finalized.
- **Critical tier:** Requires a written justification and sign-off
  from the CISO or Compliance lead to proceed at all; default
  assumption is reject.

**Owner:** Risk Analyst (Low/Medium) → Security + Legal (High) →
CISO/Compliance (Critical)

## 5. Decision

One of three outcomes, always documented in the register:

- **Approve** — tool is added to the approved list, requester notified.
- **Approve with conditions** — approved, but with specific controls
  attached (e.g., no PII inputs, scoped to specific users, quarterly
  re-review). Conditions are tracked, not just implied.
- **Reject** — documented reason given to requester; alternatives from
  the approved tool list suggested where possible.

**Owner:** Risk Analyst (records outcome), Requester (notified)

## 6. Register & periodic re-review

Every decision — approve, conditional, or reject — gets logged in
`register/reviewed_tools_register.csv` with the score, tier, decision,
and next review date. Tools don't get approved once and forgotten:
Low tier tools are re-reviewed annually, Medium every 6 months, High
tier tools get reassessed any time vendor terms or data handling
changes.

**Owner:** Risk Analyst

## Why this shape

The goal isn't to block AI adoption — it's to make sure every tool in
use has actually been looked at once, with the level of scrutiny
matched to the actual risk, instead of either rubber-stamping
everything or requiring a full security review for a public-data
summarization tool.
