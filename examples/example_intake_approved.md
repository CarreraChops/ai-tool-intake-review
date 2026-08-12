# Example Intake: AI Meeting Notetaker

## Completed intake form

**Tool name:** AI Meeting Notetaker
**Vendor / provider:** Third-party SaaS vendor
**Requested by:** People Team
**Business justification:** Automatically transcribe and summarize
internal meetings to reduce manual note-taking and improve follow-up
tracking.
**Deployment type:** SaaS (browser-based, joins video calls)
**Data touched:** Internal business data; occasionally discusses
personnel matters, rarely customer PII
**Vendor trains on submitted data?** No — confirmed via vendor's DPA,
opt-out available and enabled by default
**Data retention:** 90 days, deletable on request
**Vendor certifications:** SOC 2 Type II
**Users:** People Team + hiring managers (~15 users)
**Comparable approved tool exists?** No

## Scoring

| Dimension | Score | Notes |
|---|---|---|
| Data Sensitivity | 3 | Mostly internal, occasional personnel-sensitive discussion |
| Vendor Maturity | 3 | SOC 2 certified but mid-size vendor, limited track record |
| Transparency | 3 | Standard transcription output, no deep model documentation |
| Business Criticality | 2 | Convenience tool, not core to any critical process |
| Regulatory Exposure | 3 | Some HR-adjacent data, not directly regulated |

**Composite score: 2.85 → Medium tier**

## Decision

**Approve with conditions.**

- Users must decline recording for any meeting discussing performance
  reviews, compensation, or legal matters
- Restricted to People Team + hiring managers, not opened company-wide
- Re-review in 6 months or sooner if vendor DPA terms change

Logged in `register/reviewed_tools_register.csv`.
