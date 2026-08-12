# Example Intake: ExternalChatTool

## Background

This tool wasn't formally requested through intake — it surfaced
during a routine AI usage log review (see the companion
`ai-risk-register` project) as an unapproved tool that employees in
Support were already using to paste customer records. This example
shows how a shadow-IT discovery gets run through the same process as
a normal intake, after the fact.

## Reconstructed intake

**Tool name:** ExternalChatTool
**Vendor / provider:** Public consumer AI chat tool, no enterprise
agreement in place
**Requested by:** N/A — discovered via log review, used by Support team
**Business justification (informal, from user interviews):** Faster
drafting of customer email responses
**Deployment type:** Browser-based, personal accounts, no company SSO
**Data touched:** Customer PII — confirmed customer records were
pasted directly into prompts
**Vendor trains on submitted data?** Unclear / likely yes on the free
tier — no enterprise DPA exists since this isn't a licensed account
**Data retention:** Unknown, no contractual terms
**Vendor certifications:** None applicable (no enterprise agreement)
**Users:** At least 2 confirmed via log review, likely more
**Comparable approved tool exists?** Yes — InternalAI-Assist covers
the same use case (drafting responses) without the data exposure

## Scoring

| Dimension | Score | Notes |
|---|---|---|
| Data Sensitivity | 5 | Confirmed customer PII in prompts |
| Vendor Maturity | 2 | No enterprise agreement, no verifiable security posture |
| Transparency | 2 | No visibility into data handling or model behavior |
| Business Criticality | 3 | Used for real customer-facing communication |
| Regulatory Exposure | 4 | Customer financial-services data leaving company control |

**Composite score: 4.15 → Critical tier**

## Decision

**Reject — with an approved alternative offered.**

- Immediate guidance issued to Support: use InternalAI-Assist instead,
  which covers the same drafting use case under an enterprise
  agreement
- No CISO exception requested or granted
- Flagged to IT/Security to reinforce DLP rules blocking PII paste
  into unapproved browser tools
- Logged as **Rejected (shadow IT)** in the register, with the
  originating log-review flag referenced for traceability

This is the kind of finding that should feed back into the log-review
process (see `ai-risk-register`) — a repeated flag on the same tool is
what triggers a retroactive intake review like this one.
