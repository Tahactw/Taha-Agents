# r5 Scene 1 QA F01-F23 — Agent 15 (#66)
Signed Agent 15, 2026-12-27 17:16 EET (Cairo). Baseline: ep1-v2.mp4 blob efb7f382 61,372,040 B. Dash v3 NOT on main at QA time: every v3 verdict BLOCKED/not-measured, never PASS uninspected.

| Flaw | v2 verdict | Evidence |
|---|---|---|
| F01 Pixar 3D | REPAIR | v2 frames 3s/9s photorealistic, not Pixar 3D |
| F02 Identity | PASS | same face/hoodie 3s vs 9s |
| F03 Fast articulation | PASS | hand raised to earbud 3s, lowered 9s; real motion, frame MD5s all differ |
| F04 Gesture | PASS | inserting/touching earbud matches action 3s |
| F05 Expression | PASS | concerned 3s -> surprised/open mouth 9s |
| F06 Lip-sync timing | REPAIR | voice onset 1.055 offset 7.083 (silencedetect); mouth closed 3s during speech, open 9s after offset — inverted |
| F07 Mouth shapes | REPAIR | no phoneme shapes evidenced; frozen closed during line |
| F08 Eyes/gaze | PASS | gaze left toward mirror both grabs; blinks not-measured |
| F09 Head | PASS | head angle changes 3s->9s, no warp seen |
| F10 Hands | PASS | 5 fingers visible, anatomy plausible 3s/9s |
| F11 Earbud | PASS | right ear visible side, consistent 3s/9s (shape changes round->stem, minor) |
| F12 Glow pulse | REPAIR | small blue dot 3s, faint dot 9s; no clear pulse evidenced |
| F13 Glow timing | REPAIR | glow present before/during, no translation-moment sync evidenced |
| F14 Caption safe area | PASS | caption inside margins 3s/9s, not clipped |
| F15 Caption shaping | PASS | connected RTL correct: اليوم حصلت على سماعة لا تترجم اللغات.. بل تترجم الحقيقة |
| F16 Caption timing | REPAIR | caption still shown 9s, voice ended 7.083 |
| F17 Voice/script | BLOCKED-not-measured | AAC present; transcript not verified (no ASR) |
| F18 Onset sync | PASS | onset 1.055s in scene, caption present by 3s; exact caption-in not-measured |
| F19 Loudness | REPAIR | input_i -17.65 LUFS (target -16+-1), input_tp -3.05 dBTP PASS peak |
| F20 Continuity | PASS | bathroom/mirror consistent 3s/9s |
| F21 Transitions | BLOCKED-not-measured | scene boundary grabs at 11.5 only; xfade not inspected frame-by-frame |
| F22 Format | PASS | 1080x1920 H.264 30fps 60.000s AAC, 61,372,040 B |
| F23 Tool evidence | PASS | hyperframes_version=0.10.78 tag; audio present |

Repair instructions for Dash/production: F01 restyle Pixar 3D; F06/F07 animate mouth open during 1.055-7.083s phonemes, closed after; F12/F13 pulse glow 1.2s period synced to translation moments; F16 caption out at 7.08s; F19 loudnorm double-pass to -16 LUFS; F17 supply transcript/ASR check; F21 verify xfade at 11.9-12.4s. Media not edited. No installs/HyperFrames here. Nanolize BLOCKED.
— Agent 15
