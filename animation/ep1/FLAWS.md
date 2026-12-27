# ep1 flaws F01-F23 (Remy review, Taha ordered fix all)
F01 hook <=5s; F02 earbud glow one color; F03 dramatic actions; F04 captions smaller sequential; F05 cafe/phone strong; F06 earbud voice distinct; F07 ending <=5s; F08 music/ambient tension; F09 static transitions; F10 shock reaction strong; F11 mother entrance teased; F12 series title first second; F13 ending comment question; F14 cafe color identity; F15 close-up earbud ending; F16 clear earbud rule; F17 second person partly sincere; F18 escalating translations; F19 hero active decision; F20 next-episode promise; F21 captions no spoilers; F22 silence after mother; F23 title in video. Plus Pixar 3D style + accurate Arabic lip sync.

## Canonical numbering (r6)

This file is the canonical F01-F23 list. It supersedes Barry's provisional
r5 QA matrix used in Issues #66-#70. Earlier scene QA must be explicitly
remapped to the numbers below; do not silently renumber old verdicts.

Baseline for QA now: `animation/ep1/ep1-v2.mp4` on main, 61,372,040 bytes,
blob `efb7f382822842530a22e666afdae9d0e8e899e2`. Dash v3 is not on main at
r6 issue time: mark v3 BLOCKED/not-measured, never PASS an uninspected v3.
When v3 lands, re-QA every item against its exact path/blob.

## Acceptance checks

| ID | PASS evidence required |
|---|---|
| F01 | Hook lands within first 5.000 s; cite timestamp/frame. |
| F02 | Earbud glow uses one consistent color; cite frames per scene. |
| F03 | Dramatic character actions, not static poses/camera-only motion; cite timestamps. |
| F04 | Captions smaller and sequential, inside safe area; cite frame bounds/timing. |
| F05 | Cafe/phone beat reads strongly; cite timestamp/frame. |
| F06 | Earbud voice is audibly distinct from other voices; cite segment/measurement or mark not-measured. |
| F07 | Ending resolves within final 5.000 s; cite timestamp. |
| F08 | Music/ambient builds tension; cite segment or mark not-measured. |
| F09 | No static transitions; cite every transition timestamp. |
| F10 | Shock reaction is strong and readable; cite timestamp/frame. |
| F11 | Mother entrance is teased before reveal; cite timestamp/frame. |
| F12 | Series title appears within first 1.000 s; cite frame. |
| F13 | Ending asks a comment question; cite timestamp/frame. |
| F14 | Cafe has a consistent color identity; cite frames. |
| F15 | Ending includes an earbud close-up; cite timestamp/frame. |
| F16 | Earbud rule is stated clearly; cite caption/voice timestamp. |
| F17 | Second person reads partly sincere; cite timestamp/frame. |
| F18 | Translations escalate; cite each beat timestamp. |
| F19 | Hero makes an active decision; cite timestamp/frame. |
| F20 | Next episode is promised; cite timestamp/frame. |
| F21 | Captions contain no spoilers ahead of the reveal; cite caption timings. |
| F22 | Silence follows the mother beat; cite measured silence interval. |
| F23 | Title is present in the video; cite timestamp/frame. |

## Additional gates

- Pixar 3D style: characters/environments must read as Pixar-style 3D in
  every scene; photoreal stills are REPAIR. Cite frames per scene.
- Accurate Arabic lip sync: mouth shapes/timing must match the Arabic voice
  per speaking scene; closed/static mouths during voice are REPAIR. Cite
  voice onset/offset and frames; untranscribed voice is not-measured, not PASS.
- Format/tool evidence (vertical H.264, duration, HyperFrames version) is
  reported separately and does not substitute for any F01-F23 verdict.

Each QA report gives PASS / REPAIR / BLOCKED per F01-F23 plus the two gates,
with timestamp or measured evidence and exact repair instructions for Dash.
