---
name: targeted-resume
description: Create or revise evidence-based resumes and CVs by first identifying their purpose, then selecting the company recruitment or professor/laboratory research workflow. Use for internships, graduate roles, talent registrations, research assistant positions, direct PI outreach, and early-career academic CVs, including document layout, translation, PDF delivery, and submission-state tracking.
license: Apache-2.0
metadata:
  version: "1.0.2"
---

# Targeted resumes and research CVs

## 1. Route before writing

Follow the active workspace's rules and memory entry points. Determine the reader, selection process, requested document, explicit format limits, and career stage from the user's request and target evidence. The word “CV” and the institution's name alone do not determine the route.

| Intended use | Subworkflow to read | Governing priority |
| --- | --- | --- |
| Company recruitment, internship, graduate role, talent registration | [Company resume](references/company-resume.md) | Job requirements, relevant contributions, concise scanning and portal readability |
| Direct professor/lab outreach, research training, academic RA, research-focused academic application | [Research CV](references/research-cv.md) | Research questions, methods, personal contribution, outcomes and academic preparation |
| University/hospital research vacancy through HR or another mixed case | Read both; choose one primary route from the requested document and selection criteria | Research evidence can use a simple ATS-readable layout; obey the vacancy's template/page limit |

Explicit recipient instructions override defaults. A hospital internship is not automatically an academic CV; a scientist role at a company is not automatically an academic CV either. Do not generate two competing versions just because both routes are plausible. Infer the route when clear; otherwise ask one focused question and continue fact verification. Record the route and its reason in the working notes, not on the CV.

## 2. Establish facts and target evidence

Read the workspace's personal-background memory, relevant topic records, resume fact library and unresolved-evidence list before drafting formal claims. Check primary assets for important names, roles, dates, methods, numbers and results. Read [evidence and project naming](references/evidence-and-project-naming.md).

Use official vacancy pages, application instructions or verified correspondence for the target. For lab work, also inspect official lab/faculty pages and relevant research when needed. A publication or a request for a CV does not establish an open position. Record sources and capture dates in local working notes; keep personal facts, private paths and unpublished results out of this reusable skill.

Map target needs to supported evidence. Distinguish independent work, supervised work, team contributions, coursework, agent-assisted implementation, and future plans. No template may upgrade a claim's evidence level. Ask only about gaps that materially affect the application; omit unsupported optional claims.

## 3. Draft in the selected subworkflow

Read the chosen subworkflow before selecting sections. Prior validated documents are references for usable typography and geometry, not mandatory content structures. Select a relevant baseline; do not transplant a corporate banner, contribution strip or full academic publication list into every application.

Use concrete, natural language with enough context for the intended reader. Prefer a specific action and supported output over generic enthusiasm or self-rating. Preserve scientific meaning during translation; recheck official degree names, organisms, methods, versions, units, dates and claim strength. User comments guide revision but must be reconciled with factual accuracy and readability. Maintain one approved content master per language, with its translation relationship recorded.

## 4. Engineer and verify the artifact

Read [layout, styling and delivery](references/layout-and-delivery.md) for every document build or revision. Choose the route's typography and restrained palette deliberately. Preserve user-approved alignment and style decisions unless a concrete issue justifies a change; explain the change.

Export from the approved editable document. A different typesetting engine creates a new layout candidate, not a faithful export. Render and inspect every final PDF page, then verify extracted text and reading order. Never inherit a previous version's page count or visual approval.

Use [the artifact checker](scripts/validate_resume_artifacts.py) to catch page, size, required-text, excessive bottom-gap and small-font problems:

```text
python scripts/validate_resume_artifacts.py candidate.pdf --purpose research --layout required
python scripts/validate_resume_artifacts.py candidate.pdf --purpose company --max-pages 1 --max-bytes 2000000 --layout required
```

These are examples, not universal upload limits. Geometry thresholds are review triggers, not industry standards. Automatic checks cannot replace visual review. Investigate findings; do not suppress them merely to obtain a pass.

## 5. Deliver and preserve state

Deliver only the requested formats. Open the final report with material limitations, missing facts or evidence, and any decision the user must make (for example an unconfirmed claim or approval to send), before describing the deliverables. When editable approval and an attachment are required, provide the editable master and a verified PDF with a concise recipient-appropriate filename. Keep internal notes outside the submitted CV.

Follow [application state](references/application-state.md) when an application/contact record changes. Freeze sent artifacts by filename and hash; later feedback creates a new revision. Update workspace status, indexes and history under its memory/Git rules. Do not submit or contact anyone unless explicitly authorized.
