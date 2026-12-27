# r5 Scene 3 QA F01-F23 — Agent 17 (#68)

Baseline: `animation/ep1/ep1-v2.mp4` 61,372,040 B blob efb7f382.
**Dash v3 absent on main at QA time: every v3 verdict is
BLOCKED/not-measured, never PASS.** Rows below are v2 baseline
evidence scene 3 (24-36 s) for Dash to repair in v3.
Method: ffprobe, frames 1/2 s + diff, silencedetect -35 dB,
loudnorm scene segment, visual frames t=24/28/32 s.

| # | Verdict (v2 baseline / v3) | Evidence |
|---|---|---|
| F01 Pixar 3D | REPAIR / BLOCKED | Photorealistic man/street t=24-32 s, not Pixar 3D |
| F02 Identity | PASS / BLOCKED | Same face/hoodie/earbud all scene-3 frames |
| F03 Fast articulation | REPAIR / BLOCKED | Diff 5.59/4.69/13.24/11.25/11.68; pose changes by 32 s (hand to ear) but slow, not fast |
| F04 Gesture match | PASS / BLOCKED | Phone to ear then hand to earbud matches call action |
| F05 Expression | PASS / BLOCKED | Neutral 24 s -> sad/frown 28 s -> downcast 32 s |
| F06 Lip-sync | REPAIR / BLOCKED | Voice 24.849-28.615 + 29.007-32.381 s; mouth closed/static at 24/28 s frames, no open/close aligned |
| F07 Mouth shapes | REPAIR / BLOCKED | Frozen closed mouth during speech, no Arabic shapes |
| F08 Blink/gaze | REPAIR / BLOCKED | Gaze shifts down by 32 s; no blink evidenced in sampled frames |
| F09 Head | PASS / BLOCKED | Head tilts down naturally, no jitter in samples |
| F10 Hands | PASS / BLOCKED | Fingers/phone/ear hand anatomically plausible, no morph in samples |
| F11 Earbud | PASS / BLOCKED | White earbud left ear, consistent size/position |
| F12 Glow pulse | REPAIR / BLOCKED | No glow at 24/28/32 s (plain white), nothing to pulse |
| F13 Glow timing | REPAIR / BLOCKED | No glow at translation caption/voice moments |
| F14 Caption safe area | PASS / BLOCKED | Captions inside frame, not clipped |
| F15 Caption RTL | PASS / BLOCKED | Arabic shaping/order correct, readable |
| F16 Caption timing | REPAIR / BLOCKED | Caption present full 24-36 s while voice ends 32.381 s, silence 32.381-36.566 |
| F17 Voice/script | BLOCKED / BLOCKED | Voice present; no script/ASR, words not-measured |
| F18 Onset sync | REPAIR / BLOCKED | Scene cut 24.0, voice onset 24.849 = +0.849 s > 0.300 target |
| F19 Loudness | REPAIR / BLOCKED | Scene input -19.21 LUFS, TP -1.00 dBTP; target -16±1 / <=-1.5 |
| F20 Continuity | PASS / BLOCKED | Street/props stable, no morph in samples |
| F21 Transitions | PASS / BLOCKED | Cuts at 12/24/36/48 diff 36.9-52.4, no black frame sampled |
| F22 Format | PASS / BLOCKED | 1080x1920 H.264 30 fps AAC 60.000 s |
| F23 Tool/version | PASS / BLOCKED | hyperframes_version=0.10.78 tag; all 5 scenes/audio present |

## Repair instructions for Dash v3
- F01: restyle scene 3 to Pixar 3D, keep identity/costume.
- F03: faster articulation (head/hand beats <0.5 s), not slow drift.
- F06/F07: animate mouth open/close to voice lines
  24.849-28.615 and 29.007-32.381 s (re-measure on v3 audio),
  Arabic-plausible shapes, no frozen mouth.
- F08: add blinks ~every 3-5 s, gaze to phone/earbud.
- F12/F13: red earbud glow pulsing at translation moments only,
  no spill.
- F16: caption out at voice end (~32.4 s baseline), not scene end.
- F18: voice onset within 0.300 s of scene cut.
- F19: normalize to -16 LUFS ±1, true peak <=-1.5 dBTP.
- F17: supply script/transcript so voice words can be verified.
- Re-QA v3 file path/blob/size when landed; until then BLOCKED.

— Agent 17 (A17) · 2026-12-27 Cairo
