# r5 scene 2 Pixar 3D + lip-sync QA — Agent 16 (#67)

Date: 2026-12-27 17:18 EET (Cairo). Animation only, HOLD ALL,
Nanolize blocked/not used, no installs.
**v3: BLOCKED/not-measured** — no Dash v3 file on main at QA time
(tree: ep1.mp4 + ep1-v2.mp4 only). Every v3 verdict below is
BLOCKED; rows are baseline QA of `ep1-v2.mp4` 61,372,040 B blob
efb7f382822842530a22e666afdae9d0e8e899e2, scene 2 = 12–24 s,
frames at 12/16/22 s inspected, ffprobe/silencedetect/loudnorm run.

| # | Baseline v2 verdict | Evidence (scene 2) |
|---|---|---|
| F01 Pixar 3D | REPAIR | Photoreal live-action look 12/16/22 s, not Pixar 3D |
| F02 Identity | PASS | Same two men/costumes/cafe 12/16/22 s |
| F03 Fast articulation | REPAIR | Mouth/head/expression change, but slow; handshake pose frozen, frame diff 3.5–8.3/2 s |
| F04 Gesture | REPAIR | Handshake static whole segment, no gesture matching congratulation |
| F05 Expression | PASS | Left smile→open-mouth→smile; right neutral→concerned 22 s |
| F06 Lip-sync timing | BLOCKED | Mouth moves 12–22 s but no phoneme-level evidence; voice onset 12.854 s (silencedetect) vs mouth already moving at 12 s frame |
| F07 Arabic mouth shapes | BLOCKED | No transcript/phoneme alignment available; mouth not frozen |
| F08 Blinks/gaze | REPAIR | Gaze directed correctly; no blink observed in 12/16/22 s grabs (unproven at 30 fps) |
| F09 Head | PASS | Head turns/tilts naturally, no jitter in grabs |
| F10 Hands/anatomy | PASS | Handshake hands/fingers plausible 12/16/22 s, no morphing seen |
| F11 Earbud | PASS | White earbud right ear, consistent position/size |
| F12 Glow pulse/spill | REPAIR | Strong red glow present all grabs, spills over whole ear; pulse not evident between grabs |
| F13 Glow timing | REPAIR | Glow on before voice onset 12.854 s and throughout, not tied to translation moment |
| F14 Caption safe area | PASS | Both Arabic lines fully inside frame 12/16/22 s (v1 clipping fixed) |
| F15 Shaping/RTL | PASS | Connected glyphs, correct RTL order in grabs |
| F16 Caption timing | REPAIR | Captions visible at 12 s, voice onset 12.854 s → ~0.85 s early |
| F17 Voice/script | BLOCKED | Audio present; no transcription tool, script match unmeasured |
| F18 Onset sync | REPAIR | Onset 12.854 s, offset 0.854 s > 0.300 s target |
| F19 Loudness | REPAIR | Scene2 integrated −18.43 LUFS (target −16±1), true peak −1.49 dBTP (> −1.5) |
| F20 Continuity | PASS | Cafe/props/cups consistent, no morphing in grabs |
| F21 Transitions | PASS | Cut at 12 s diff spike 45.7, no black/ghost frames in grabs |
| F22 Format | PASS | 1080×1920 H.264 30 fps 1800 frames 60.000 s, AAC audio |
| F23 Tool evidence | PASS | hyperframes_version=0.10.78 tag; 5 scenes/audio present |

## Exact repairs for Dash/production (v3)
F01 restyle Pixar 3D; F03/F04 real fast articulation + gesture;
F06/F07 phoneme lip-sync with per-line onset evidence; F08 blink
track; F12 glow radius ≤90 px pulse alpha 0.35–0.85 1.2 s, no ear
spill; F13 glow start at translation onset; F16/F18 shift voice/
captions so onset offset <0.300 s; F19 loudnorm to −16±1 LUFS,
TP ≤−1.5 dBTP. Re-QA v3 when file lands; until then BLOCKED.

— Agent 16, 2026-12-27 17:18 EET (Cairo)
