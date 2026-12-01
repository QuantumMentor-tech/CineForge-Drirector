# Google Flow Video Prompt (`SHT-###`)

> Compact single-shot prompt record. Keep the **Copyable Prompt** block strictly free of internal IDs, troubleshooting notes, unverified UI settings, or explanatory preambles.

---

## A. Prompt Identity
- **Project / Film ID:** `<Title or ID>` | **Scene ID:** `SCN-###` | **Shot ID:** `SHT-###`
- **Prompt Revision:** `<v1.0>` | **Source Shot-Plan Revision:** `<Rev>`
- **Approval Status:** `<APPROVED | PROPOSED | AWAITING_APPROVAL | BLOCKED>`
- **Intended Generation Mode:** `<Text-to-Video | Ingredients | Frames | Model-Neutral (NEEDS_VERIFICATION)>`

---

## B. Copyable Prompt (Paste into Google Flow)

```text
<Shot size, angle, and camera behavior>. <Primary subject with only shot-relevant canonical traits, wardrobe, and prop state>. <Observable action sequence from starting state to outcome>. <Relevant environment, lighting motivation, atmosphere, and visual style>. <Audio/dialogue cues only if supported and intended>. <Intended visual ending state of the clip>.
```

---

## C. Prompt Intent
- **Objective:** `<What this clip must communicate for SCN-### / Beat B#>`
- **Evaluation Target:** `<Key visual result the user should verify after rendering>`

---

## D. Required References (Manual User Selection in Flow)
- `<None (text-only) | CHAR-### / LOC-### / PROP-### — Actual asset/path: <filename or MISSING>; Selection status: <Available | Supplied | Missing | Unresolved>; Preserve: <features>>`

---

## E. Settings Checklist (Select in Google Flow UI)
- **Model:** `<User choice / Veo 3.1 (NEEDS_VERIFICATION for account tier)>`
- **Duration:** `<NEEDS_VERIFICATION — select in Flow UI>`
- **Aspect Ratio / Resolution / Outputs:** `<NEEDS_VERIFICATION — select in Flow UI>`
- **Frame Inputs:** `<None | Start Frame: <file/MISSING> | End Frame: <file/MISSING>>`

---

## F. Continuity Requirements (Check Post-Generation)
- **Opening State:** `<Subject position, wardrobe, prop condition, lighting>`
- **Ending State:** `<Expected final state to hand off to next shot>`
- **Must Not Drift:** `<Critical identity, prop, or spatial constraints>`

---

## G. Assumptions & Limitations
- `<List ASSUMPTION / UNRESOLVED / NEEDS_VERIFICATION items; N/A if none>`

---

## H. Readiness Recommendation
- **Status:** `<Ready | Ready with assumptions | Awaiting approval | Blocked>` (`<Workflow Status>`) — **Reason:** `<Concise justification>`

