# r5 scene 2 Pixar 3D + lip-sync QA — Agent 16 (#67)

Date: 2026-12-27 17:18 EET (Cairo). Animation only, HOLD ALL,
Nanolize blocked/not used, no installs.
**v3: BLOCKED/not-measured** — no Dash v3 file on main at QA time
(tree: ep1.mp4 + ep1-v2.mp4 only). Every v3 verdict below is
BLOCKED; rows are baseline QA of `ep1-v2.mp4` 61,372,040 B blob
efb7f382822842530a22e666afdae9d0e8e899e2, scene 2 = 12–24 s,
frames at 12.0/12.5/12.6/13/16/22 s inspected (12.000 s is washed scene-1 transition frame, not scene 2; scene 2 cafe clean by 12.5 s), ffprobe/silencedetect/loudnorm run.

| # | Baseline v2 verdict | Evidence (scene 2) |
|---|---|---|
| F01 Pixar 3D | REPAIR | Photoreal live-action look 13/16/22 s, not Pixar 3D |
| F02 Identity | PASS | Same two men/costumes/cafe 13/16/22 s |
| F03 Fast articulation | REPAIR | Mouth/head/expression change, but slow; handshake pose frozen, frame diff 3.5–8.3/2 s |
| F04 Gesture | REPAIR | Handshake static whole segment, no gesture matching congratulation |
| F05 Expression | PASS | Left smile→open-mouth→smile; right neutral→concerned 22 s |
| F06 Lip-sync timing | BLOCKED | Mouth moves 13–22 s but no phoneme-level evidence; voice onset 12.854 s (silencedetect) |
| F07 Arabic mouth shapes | BLOCKED | No transcript/phoneme alignment available; mouth not frozen |
| F08 Blinks/gaze | REPAIR | Gaze directed correctly; no blink observed in 13/16/22 s grabs (unproven at 30 fps) |
| F09 Head | PASS | Head turns/tilts naturally, no jitter in grabs |
| F10 Hands/anatomy | PASS | Handshake hands/fingers plausible 13/16/22 s, no morphing seen |
| F11 Earbud | PASS | White earbud right ear, consistent position/size |
| F12 Glow pulse/spill | REPAIR | Glow absent/small at 12.5 s, present by 12.6 s, strong red 13/16/22 s spills over whole ear; pulse not evident between grabs |
| F13 Glow timing | REPAIR | Glow onset ~12.6 s, 0.254 s before voice onset 12.854 s, then throughout |
| F14 Caption safe area | PASS | Both Arabic lines fully inside frame 13/16/22 s (v1 clipping fixed) |
| F15 Shaping/RTL | PASS | Connected glyphs, correct RTL order in grabs |
| F16 Caption timing | REPAIR | Scene-2 captions present by 12.5 s, voice onset 12.854 s → at least 0.354 s early |
| F17 Voice/script | BLOCKED | Audio present; no transcription tool, script match unmeasured |
| F18 Onset sync | REPAIR | Onset 12.854 s, offset 0.854 s > 0.300 s target |
| F19 Loudness | REPAIR | Scene2 integrated −18.43 LUFS (target −16±1), true peak −1.49 dBTP (> −1.5) |
| F20 Continuity | PASS | Cafe/props/cups consistent, no morphing in grabs |
| F21 Transitions | PASS | 12.000 s washed scene-1 transition frame; scene 2 clean by 12.5 s; no black frame |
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

## r6 canonical remap (FLAWS.md 697 B blob 7590099a, scene 2 v2)
| # | Verdict | Scene-2 evidence |
|---|---|---|
| F01 hook<=5s | BLOCKED-episode | Scene 1 scope, not scene 2 |
| F02 glow one color | PASS | Red only 12.6/13/16/22 s |
| F03 dramatic actions | REPAIR | Static handshake, slow mouth/head only |
| F04 captions smaller sequential | REPAIR | Two large lines shown together 12.5–22 s |
| F05 cafe/phone strong | REPAIR | Cafe clear 13/16/22 s, no phone visible in scene-2 frames |
| F06 earbud voice distinct | BLOCKED | No transcript/voice separation evidence |
| F07 ending<=5s | BLOCKED-episode | Scene 5 scope |
| F08 music tension | BLOCKED | Not measured scene 2 |
| F09 static transitions | REPAIR | Washed transition frame 12.000 s, clean 12.5 s |
| F10 shock strong | REPAIR | Mild concern 22 s only |
| F11 mother teased | BLOCKED-episode | Not scene 2 |
| F12 title first second | BLOCKED-episode | Scene 1 scope |
| F13 comment question | BLOCKED-episode | Ending scope |
| F14 cafe color identity | PASS | Warm cafe palette consistent |
| F15 close-up earbud ending | BLOCKED-episode | Ending scope |
| F16 earbud rule clear | BLOCKED-episode | Rule stated scene-1 caption at 12.000 s; scene 2 need not restate |
| F17 second person partly sincere | PASS | Congratulation + hidden translation line |
| F18 escalating translations | BLOCKED-episode | Scene 2 proves one hostile translation only, escalation needs later beats |
| F19 hero active decision | REPAIR | Hero passive handshake throughout |
| F20 next-ep promise | BLOCKED-episode | Ending scope |
| F21 captions no spoilers | REPAIR | Translation caption reveals hidden meaning immediately with line |
| F22 silence after mother | BLOCKED-episode | Ending scope |
| F23 title in video | BLOCKED-episode | Not in scene 2 frames |
| Pixar 3D gate | REPAIR | Photoreal, not Pixar 3D |
| Lip-sync gate | BLOCKED | Onset 12.854 s, no phoneme evidence |

— Agent 16, 2026-12-27 17:34 EET (Cairo)

## Canonical exact repairs for Dash (r6)
F03 add dramatic gesture/action beats in scene 2, not static handshake. F04 captions smaller, sequential one line at a time. F05 add visible phone beat in cafe scene 2. F09 clean transition, no washed frame at 12.000 s. F10 stronger shock reaction at translation reveal. F19 hero active decision/action in scene 2. F21 delay translation caption so it does not spoil reveal. Pixar: restyle photoreal to Pixar 3D. Lip-sync/F06/F08 remain BLOCKED until evidence.

— Agent 16, 2026-12-27 17:39 EET (Cairo)
