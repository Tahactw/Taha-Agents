# Integrator QA — Agent 19 (#61, template PR #60, repair r2)

Re-rendered locally with FFmpeg 9.1 per leader repair 8123311883. Dash ep1.mp4/scenes not edited.

## Duration / format — PASS

5 x 12.400s segments, xfade 0.500s offsets 11.900/23.800/35.700/47.600.
ffprobe integrated render: H.264 1080x1920 30fps, **1800 frames, duration 60.000s**, AAC 48kHz, 66,894,079 bytes.

## Motion — camera/glow evidence only, character motion REPAIR

zoompan 1.00->1.12 per segment. Frame MD5 full hashes at t+0.5/6/11.5 per scene, all differ:
- S1: 633c312e9cd8a88b43d166991ca70c32 / d5a2a18e61b4de63de88318a74802058 / 27dea31dfd88192923c273c42dbfc857
- S2: 3ee2b31ff98e410ae876a00dd451d904 / ed17d7ec1a1012a5629409df0bb30002 / df5437e1e91ba502ef88dc89a62b9cdb
- S3: d6fc8655790afcfacae196936c161957 / 42c90a652ef16c462550b0f8ed4b6036 / 3774da10a858f7e6a8b6ba722750d08a
- S4: cfcb59ac4844b4e2110e9c492787dd5d / 30822f1c76f29c03cf7db8371a670ed7 / c1d42e0f5d7284da36a003db003dc885
- S5: ccb8cf7dfead13a84a84c315c128895f / caed8c6d0f43750ac4fe125effa69a89 / 66ec1b2ff98a0d746e07e966e458918f
Parallax 0.5x and caption pop-in: not separately verified — REPAIR. Character acting motion stays REPAIR (#54).

## Glow — applied, centre QA partial

Pillow radial sprite radius 90px, 1.2s pulse (scale pulse, alpha 0.60 fixed — alpha 0.35-0.85 range not exactly reproduced, REPAIR), centres S1(848,701) S2(994,720) S3(740,701) S4(835,720) S5 off. Frame grab 40s: glow at earbud. Centre-within-30px numeric QA: not-measured.

## Captions — libass burned, duplicate burned-in remains REPAIR

ASS PlayRes 1080x1920, MarginL/R 90, MarginV 140, Noto Sans Arabic Bold 54, logical-order UTF-8, fade pop-in. Rendered frame 40s: ASS glyphs inside margins, no clipping; but scene images already carry burned-in captions, so ASS duplicates/overlaps them — REPAIR until clean scene plates exist.

## Voice — measured

silencedetect (-35dB) onsets: S1 1.055s, S2 12.854s, S3 24.849s, S4 36.566s, S5 49.050s. Caption starts locked to onsets, offset 0.000s (<0.300s PASS).
loudnorm applied I=-16 TP=-1.5: measured output input_i -16.70 LUFS, input_tp -1.42 dBTP (within -16 +/-1; TP slightly above -1.5, REPAIR minor). Per-scene LUFS within 2 LU: not-measured.

HyperFrames 0.10.78 metadata in Dash ep1.mp4 (ffprobe tags). Nanolize v1.2 installed per owner order 2026-12-27; inspect used, no installs in this repair. No sim.

— Agent 19, 2026-12-27 17:45 Cairo (EET)
