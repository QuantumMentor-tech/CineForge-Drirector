# Google Flow Capability Reference

> **Purpose:** Isolates mutable, platform-specific Google Flow and Veo capabilities from core prompting principles. Every platform claim must cite an official source and verification date, or be explicitly marked `NEEDS_VERIFICATION`.
> **Last Verified Date:** `2026-12-01` (via web search against official Google Help & Google DeepMind documentation).

---

## 1. Evidence Hierarchy

1. Official Google Flow Help documentation (`support.google.com/flow/answer/16353334`, `support.google.com/flow/answer/16352836`).
2. Official Google DeepMind Veo model & prompt guides (`deepmind.google/models/veo/`, `deepmind.google/models/veo/prompt-guide/`).
3. Clearly dated official Google release notes.
4. Offline / unverified fallback: never invent model names, durations, quotas, or UI controls; emit model-neutral prompts and mark settings `NEEDS_VERIFICATION`.

---

## 2. Capability Verification Matrix

| Capability / Feature | Verified Understanding | Mode / Model / Input Notes | Known Restrictions & Dependencies | Official Source | Date Verified | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Text-to-Video Prompting** | Natural-language prompt box describing subject, action, environment, framing, camera, lighting, and style. | Core Flow video creation mode. | Output quality degrades if overloaded with contradictory camera/action cues. | `support.google.com/flow/answer/16353334` | `2026-12-01` | `CONFIRMED` |
| **Model Selection in Prompt Settings** | Users can switch underlying video/image models in Flow settings (e.g., Veo 3.1 family — Lite, Fast, Quality — and Gemini Omni Flash for video; Nano Banana Pro for imagery). | Availability depends on user subscription tier and active Flow rollout. | Exact model list and credit/quota rules vary by account and region. | `support.google.com/flow/answer/16352836` | `2026-12-01` | `CONFIRMED` (tier availability: `NEEDS_VERIFICATION`) |
| **Ingredients (Reference Assets)** | Visual references dragged into the prompt box to lock character, object, or style consistency; `@` mention syntax can reference custom characters/avatars. | Requires user to manually upload/select assets in Flow UI. | Textual asset IDs (`CHAR-001`) do not auto-load files; max ingredient count per mode varies. | `support.google.com/flow/answer/16353334` | `2026-12-01` | `CONFIRMED` (max count/format limits: `NEEDS_VERIFICATION`) |
| **Frames (Start & End Frame Conditioning)** | `+ Add start frame` anchors opening composition; `+ Add end frame` anchors closing composition so Flow interpolates motion between them. | Frames generation mode. | Model-dependent; requires actual image files supplied by user. | `support.google.com/flow/answer/16353334` | `2026-12-01` | `CONFIRMED` (per-model support: `NEEDS_VERIFICATION`) |
| **Native Audio & Spoken Dialogue** | Veo 3 / 3.1 supports explicit audio cues (ambient/SFX) and spoken dialogue in quotation marks. | Text/video prompting in supported Veo 3+ models. | Exact voice identity persistence, pronunciation, and lip-sync accuracy are not guaranteed across clips. | `deepmind.google/models/veo/prompt-guide/` | `2026-12-01` | `CONFIRMED` (cross-clip voice lock: `NEEDS_VERIFICATION`) |
| **Clip Durations, Aspect Ratios & Resolutions** | Platform UI exposes selectable duration, aspect ratio, resolution, and output count controls. | Model- and tier-dependent. | Do not hard-code universal seconds (e.g., 4s/8s) or resolutions without user/UI confirmation. | `support.google.com/flow/answer/16352836` | `2026-12-01` | `NEEDS_VERIFICATION` (exact values vary by active model) |
| **Video Extension & Video-to-Video Editing** | Extending or editing existing generated clips within Flow. | Model- and mode-dependent. | Feature availability, max extension length, and reference-preservation behavior require live UI check. | `support.google.com/flow/answer/16353334` | `2026-12-01` | `NEEDS_VERIFICATION` |

---

## 3. Offline & Unverified-Mode Rules

When offline or when a user's active Flow model/tier cannot be inspected:
- Default to **model-neutral natural-language prompting**.
- Place Model, Duration, Aspect Ratio, Resolution, Output Count, and Mode in the external **Settings Checklist** marked `[NEEDS_VERIFICATION — select in Google Flow UI]`.
- Never claim live verification was performed offline.

