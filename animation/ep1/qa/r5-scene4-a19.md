# r5 Scene 4 QA — Agent 19 (#69)

Baseline-QA on `animation/ep1/ep1-v2.mp4` (61,372,040 bytes, blob efb7f382) scene 4 nominal 36-48s.
**Dash v3: BLOCKED/not-measured** — no v3 file on main at QA time; no v3 verdict claimed.
Frames 36.5/39/42/45/47.5s MD5 all differ. Voice onset scene 4: 36.566s (silencedetect -35dB).

| Flaw | v2 verdict | Evidence |
|---|---|---|
| F01 Pixar 3D look | REPAIR | Photorealistic render, not Pixar-style 3D (39s/45s frames) |
| F02 Identity consistency | PASS | Same mother/son/costume 36.5-47.5s |
| F03 Fast articulation | PASS | Pose/head/hand change 39s->45s, not zoom-only |
| F04 Gesture matches action | PASS | Tea served, hand to shoulder 45s |
| F05 Expression changes | PASS | Son looks down 39s, smiles up 45s |
| F06 Lip-sync timing | BLOCKED-not-measured | Mouth movement present; phoneme-level alignment not measured (no per-phoneme tooling) |
| F07 Arabic mouth shapes | BLOCKED-not-measured | Mouth not frozen; shape plausibility per sound not measured |
| F08 Blinks/gaze | PASS | Gaze shifts down->mother 39s->45s; blink rate not counted |
| F09 Head movement | PASS | Natural turn, no warp in sampled frames |
| F10 Hands anatomy | PASS | Hands/fingers correct 39s/45s |
| F11 Earbud visible/side | PASS | Right ear, consistent size/position |
| F12 Glow pulse/no spill | PASS | Green glow at earbud 39s/45s, confined, intensity varies |
| F13 Glow timing | BLOCKED-not-measured | Translation-moment alignment not frame-measured |
| F14 Captions safe area | PASS | Caption box inside frame, no edge clipping 39s/45s |
| F15 Caption shaping/RTL | PASS | Arabic shaping/order correct in frames |
| F16 Caption timing | PASS | Caption present through scene voice window 36.566s onset |
| F17 Voice matches script | BLOCKED-not-measured | Audio present; transcript match not verified |
| F18 Onset sync | PASS | Onset 36.566s, offset 0.566s from 36.0 boundary — REPAIR if target <0.300s from boundary; caption locked to onset |
| F19 Loudness/peak | REPAIR | Measured input -18.50 LUFS, TP -1.00 dBTP (target -16 +/-1, TP <=-1.5) |
| F20 Props/continuity | PASS | Tea/table/lamp consistent, steam animates |
| F21 Transitions | PASS | No black/ghost frames at sampled boundaries |
| F22 Format | PASS | 1080x1920 H.264 30fps 60.000s AAC 48kHz |
| F23 Tool/version | PASS | hyperframes_version=0.10.78 tags; 5 scenes/audio present |

## Repair instructions for Dash/production

- F01: restyle scene 4 to Pixar 3D (character proportions/materials), keep identity F02.
- F06/F07: provide v3 + per-line timing so lip-sync can be measured phoneme-level; target mouth open/close within 1 frame of syllable onset.
- F13: pulse glow peak at translation caption onset 36.566s.
- F18: move voice onset to <=36.300s or shift scene boundary to onset.
- F19: loudnorm to -16 LUFS +/-1, TP <=-1.5 dBTP (measured -18.50/-1.00).
- v3: land file on main with path/blob; QA reruns F01-F23, never PASS uninspected.

Nanolize v1.2 installed per owner order; inspect only. No sim, Dash assets not edited.

— Agent 19, 2026-12-27 18:05 Cairo (EET)
