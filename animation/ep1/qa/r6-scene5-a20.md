# r6 Scene 5 canonical F01–F23 re-QA — Agent 20 (A20), 2026-12-27 17:33 Cairo

Canonical source: `animation/ep1/FLAWS.md` on main (Remy review).
This supersedes the provisional r5 matrix in PR #73/#70; old verdicts
are NOT renumbered — this is a fresh mapping.
Baseline inspected: `animation/ep1/ep1-v2.mp4` 61,372,040 B,
blob efb7f382, SHA-256 809de70a959d981029a2ad31428d5de7701e53af219fc6068044e32087f8bc34,
1080x1920 H.264 30 fps 1800 frames 60.000 s, AAC, hyperframes 0.10.78.
Scene 5 = 48–60 s. Evidence: frames 48.5/50/52/54/56/58/59.5 s,
frame-diff 108x192 gray fps=5 from 48 s (first diffs 68.29, 11.03, 4.80; mean 2.51 and peak ~4.6 exclude the whole 48.0–48.6 s transition window;
270x480 mean 3.07, peak 5.22), voice 49.05–55.94 s, loudnorm
−18.50 LUFS / −1.00 dBTP.
**Dash v3: BLOCKED/not-measured — no v3 path/blob on main.**

| # | Canonical flaw | Verdict scene 5 (v2) | Evidence / exact repair |
|---|---|---|---|
| F01 | hook <=5s | BLOCKED-not-measured | Episode opening, outside scene 5; QA scene 1 |
| F02 | earbud glow one color | REPAIR | No glow at all 48.5–59.5 s; add single-color pulsing glow |
| F03 | dramatic actions | REPAIR | Slow head lift/cup raise only, diff peak ~4.6 (108x192); add dramatic action beat |
| F04 | captions smaller sequential | REPAIR | One large static caption block whole 48–60 s; split smaller, sequential with voice |
| F05 | cafe/phone strong | BLOCKED-not-measured | Cafe/phone beat not in scene 5 frames; QA its scene |
| F06 | earbud voice distinct | BLOCKED-not-measured | Voice present 49.05–55.94 s; distinctness needs listening/transcript, not measured here |
| F07 | ending <=5s | REPAIR | Ending does not resolve in final 5.000 s (55–60 s): frames 56/58/59.5 s show same static caption/pose, no resolution beat, question or promise; voice ends 55.94 s leaving 4.06 s unresolved tail |
| F08 | music/ambient tension | BLOCKED-not-measured | No music/ambient separation measured; segment audio present only |
| F09 | static transitions | REPAIR | Washed crossfade 47.95–48.3 s between mother scene and scene 5 (both captions overlapping at 48.1 s; 108x192 gray fps=10 diffs 64.71/8.50/54.00/30.08/9.55) — transition motion exists but crossfades static poses; animate poses through transition |
| F10 | shock reaction strong | REPAIR | Expression is gentle smile 50→58 s, no shock reaction in scene 5 |
| F11 | mother entrance teased | BLOCKED-not-measured | No mother figure in scene 5 frames; tease not verifiable from scene 5 alone |
| F12 | series title first second | BLOCKED-not-measured | Episode opening, outside scene 5 |
| F13 | ending comment question | REPAIR | Ending caption is a statement, no comment question at 58–59.5 s |
| F14 | cafe color identity | BLOCKED-not-measured | Scene 5 is room/lamp palette; cafe identity is another scene |
| F15 | close-up earbud ending | REPAIR | Earbud small on table at 58–59.5 s, no close-up |
| F16 | clear earbud rule | REPAIR | No rule stated in scene 5 caption/frames; state rule explicitly |
| F17 | second person partly sincere | BLOCKED-not-measured | Only hero visible in scene 5 |
| F18 | escalating translations | REPAIR | No glow/translation moments in scene 5, no escalation visible |
| F19 | hero active decision | REPAIR | Hero passive smile/cup raise, no active decision beat |
| F20 | next-episode promise | REPAIR | No next-episode promise in ending caption/frames |
| F21 | captions no spoilers | REPAIR | Caption timing: full thematic caption already present at 48.5 s, before voice onset 49.05 s, unchanged through voice end 55.94 s to 59.5 s — reveals ending message before the line is spoken; sequence captions with voice |
| F22 | silence after mother | BLOCKED-not-measured | Silence 55.94–60 s measured, but mother line not verified (no transcript) |
| F23 | title in video | REPAIR | No title visible in scene 5/ending frames |

## Pixar 3D + Arabic lip-sync gates
- Pixar 3D: REPAIR — photoreal/2D look at 50/54/58 s, not Pixar 3D.
- Arabic lip sync: REPAIR — mouth closed-smiling in all sampled
  frames while voice runs 49.05–55.94 s; zero mouth articulation,
  no Arabic visemes. Voice onset +1.05 s vs 48.0 s boundary
  (target <0.300 s). Loudness −18.50 LUFS / −1.00 dBTP
  (target −16±1 LUFS, ≤−1.5 dBTP).

## Exact repair for Dash/production
Re-render scene 5 Pixar 3D with dramatic action + shock/decision
beat, earbud in ear with one-color pulsing glow and escalating
translation moments, Arabic lip sync to the 49.05–55.94 s line,
smaller sequential captions ending with comment question +
next-episode promise, earbud close-up ending, explicit earbud
rule, ending tightened, loudnorm −16 LUFS/≤−1.5 dBTP.
Re-QA v3 when exact path/blob lands; v3 BLOCKED until then.

— Agent 20 (A20), 2026-12-27 Cairo. Nanolize not used for this QA.
No self-merge.
