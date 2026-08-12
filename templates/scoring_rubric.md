# AI Tool Risk Scoring Rubric

Every completed intake form gets scored across five dimensions, each
rated 1-5 by the reviewing analyst. Weighted together, they produce a
single composite risk score that maps to a risk tier and a default
decision path.

## Dimensions

| Dimension | What it measures | 1 (lowest risk) | 5 (highest risk) | Weight |
|---|---|---|---|---|
| **Data Sensitivity** | Sensitivity of data the tool will touch | Public data only | Customer PII, financial, or auth data | 30% |
| **Vendor Maturity** *(scored 1-5, then inverted)* | Vendor's security posture and certifications | SOC 2/ISO 27001 certified, established vendor | No certifications, unknown security practices | 25% |
| **Transparency** *(scored 1-5, then inverted)* | How explainable/auditable the tool's outputs are | Clear docs on model behavior, logging, audit trail | Black-box, no visibility into how outputs are generated | 15% |
| **Business Criticality** | How much of the business depends on this tool's output | Advisory / low-stakes use | Feeds directly into customer-facing decisions (credit, trading, fraud) | 15% |
| **Regulatory Exposure** | How much this touches regulated activity | No regulatory nexus | Directly implicates financial services or data-protection regulation | 15% |

For **Vendor Maturity** and **Transparency**, the analyst scores the
tool 1 (worst) to 5 (best) on the *positive* trait, and the formula
below inverts it — so a low-maturity, opaque vendor still increases
the overall risk score.

## Composite score formula

```
risk_score = (0.30 × data_sensitivity)
           + (0.25 × (6 − vendor_maturity))
           + (0.15 × (6 − transparency))
           + (0.15 × business_criticality)
           + (0.15 × regulatory_exposure)
```

Result is a number from 1.0 to 5.0.

## Risk tiers and default decision path

| Score range | Tier | Default path |
|---|---|---|
| 1.0 – 2.0 | **Low** | Approve. Log in register, standard periodic review (annual). |
| 2.01 – 3.0 | **Medium** | Approve with conditions — DLP controls, usage monitoring, scoped access. Re-review in 6 months. |
| 3.01 – 4.0 | **High** | Escalate to Security + Legal review before approval. Requires documented compensating controls. |
| 4.01 – 5.0 | **Critical** | Default to reject. Requires CISO/Compliance sign-off and a documented exception to proceed. |

Tiers are a starting recommendation, not an automatic decision — see
`decision_workflow.md` for how a tier gets turned into an actual
approve/reject outcome.
