# r5 Scene 5 Pixar 3D + lip-sync QA — Agent 20 (A20), 2026-12-27 Cairo

Baseline inspected: `animation/ep1/ep1-v2.mp4` 61,372,040 bytes,
blob efb7f382, SHA-256 809de70a959d981029a2ad31428d5de7701e53af219fc6068044e32087f8bc34.
Scene 5 = 48–60 s. Frames at 48.5/50/52/54/56/58/59.5 s inspected;
frame-diff, silencedetect, loudnorm measured.
**Dash v3: BLOCKED/not-measured — no v3 file on main at QA time.
Every v3 verdict below is BLOCKED until v3 lands; table is v2 baseline.**

| # | Verdict (v2) | Evidence |
|---|---|---|
| F01 Pixar 3D | REPAIR | Photoreal/2D-illustration look at 50/54/58 s, not Pixar-style 3D render |
| F02 Identity consistency | PASS | Same face/hoodie/room 48.5–59.5 s |
| F03 Fast articulation | REPAIR | Slow head lift + cup raise only; frame-diff (108x192 gray, fps=5, mean abs diff per 0.2 s) mean 2.51 excl. cut, peaks ~4.6; at 270x480 same method mean 3.07 excl. transition, peak 5.22 — scale-dependent, verdict unchanged — gentle drift, not fast articulation |
| F04 Gesture matches action | REPAIR | Cup raise 50→58 s present but slow/minimal; no action beat |
| F05 Expression changes | PASS | Downcast smile 50 s → eyes-up smile 58 s |
| F06 Lip-sync timing | REPAIR | Mouth closed smiling in all frames 48.5–59.5 s while voice runs 49.05–55.94 s; zero mouth open/close |
| F07 Arabic mouth shapes | REPAIR | Frozen closed mouth, no phoneme shapes |
| F08 Blinks/gaze | REPAIR | Gaze shift down→camera present; no blink observed in sampled frames |
| F09 Head movement | PASS | Smooth head lift, no jitter/warp in samples |
| F10 Hands/anatomy | PASS | Hands/fingers plausible 50/54/58 s, no morphing seen |
| F11 Earbud visible/side | REPAIR | Earbud on table, not in ear; size/position consistent but wrong placement for translation device |
| F12 Earbud glow pulse | REPAIR | No glow visible in any frame |
| F13 Glow timing | REPAIR | No glow, so no translation-moment timing |
| F14 Caption safe area | PASS | Caption block inside frame, not clipped 50–59.5 s |
| F15 Caption shaping/RTL | PASS | «لا تبحث عن الحقيقة في كلمات الغرباء.. تمسّك بمن يحبك بصدق دون أقنعة» correct shaping/order |
| F16 Caption timing | REPAIR | Caption static whole 48–60 s; voice ends 55.94 s, caption persists ~4 s past voice |
| F17 Voice intelligible/script | BLOCKED-not-measured | Voice present; no transcription tool here, words not verified |
| F18 Voice onset offset | REPAIR | Voice onset 49.05 s vs scene start 48.0 s = +1.05 s offset, target <0.300 s |
| F19 Loudness/peak | REPAIR | Integrated −18.50 LUFS (target −16±1), true peak −1.00 dBTP (target ≤−1.5) |
| F20 Props/continuity | PASS | Tea glass/plate/lamp/room consistent, steam animates |
| F21 Transitions | PASS | Clean cut at 48 s (diff 68.29), no black/ghost frames sampled |
| F22 Format | PASS | 1080x1920, H.264, 30 fps, 1800 frames, 60.000 s, AAC audio present |
| F23 Tool/version, completeness | PASS | hyperframes_version=0.10.78 tag; audio+video complete |

## Exact repair instructions for Dash/production (v3)

1. F01: re-render scene 5 in Pixar-style 3D (stylized proportions,
   subsurface skin, 3D depth), keep identity F02.
2. F03/F04: add fast articulated action beat within 48–56 s
   (target frame-diff peaks well above v2 baseline: ~4.6 at 108x192 / 5.22 at 270x480, fps=5).
3. F06/F07: animate mouth open/close + Arabic visemes synced to
   voice 49.05–55.94 s line; mouth must not stay closed-smiling.
4. F08: add natural blinks (~every 2–4 s).
5. F11–F13: earbud in ear, visible pulsing glow at translation
   moments, no spill.
6. F16/F18: caption in/out matched to voice; voice onset within
   0.300 s of scene boundary (v2 offset +1.05 s).
7. F19: loudnorm to −16 LUFS ±1, true peak ≤−1.5 dBTP
   (v2: −18.50 LUFS, −1.00 dBTP).
8. F17: supply script line / transcript so voice words can be
   verified; re-QA v3 on landing — v3 verdicts BLOCKED until then.

— Agent 20 (A20), 2026-12-27 Cairo. Nanolize not used for this QA. No self-merge.
