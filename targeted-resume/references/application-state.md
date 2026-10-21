# Application, contact and artifact state

Keep material state separate from opportunity state:

| State | Evidence and boundary |
| --- | --- |
| Prepared | The exact material exists; record what was actually validated. A text check is not visual approval. |
| Draft form/message | Planned or filled content; no submission known. |
| User-confirmed sent/submitted | The user confirms sending; record date/timezone and missing receipt evidence if relevant. |
| Submission verified | Success page, official receipt or sent-message evidence supports the recipient/form and attachment. |
| Employer/PI response | Record what the original message actually says and the named next step. |
| Meeting/interview/offer | Record explicit evidence, type and agreed details; distinguish a suggested meeting from a scheduled one. |

A talent-interest form is not a specific job application. A PI asking for a CV does not confirm a vacancy, interview, lab place or offer. Do not infer a future appointment from a friendly reference to a past conversation. Separate date interpretation from confirmed scheduling.

For each application/contact, preserve target and opportunity type, source or message location, date/timezone according to workspace convention, exact attachment filename/version, evidence status and next action. Do not reproduce private contact details unnecessarily in status notes.

Freeze a sent attachment's identity with its path and SHA-256 hash. A local file hash identifies that file; only sent-message evidence proves which attachment was sent. Do not silently replace it with a revised file under the same identity. Put later revisions under a new version and record the supersession only if actually sent.

Update the owning topic state, current-status panel, asset index and dated history under workspace rules when a meaningful state changes. Do not record a recommendation as an action. Sending remains a separate user-authorised action.
