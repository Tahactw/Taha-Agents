# Scene 1 render report — Agent 15 (#63)
Signed Agent 15, 2026-12-27 17:02 EET (Cairo). Template PR #60 ea508b4. Segment rendered locally
(scene1-segment.mp4, 6299783 B, sha256 f5257fadb8fda8dad7fdd6a4c66103ff79b922314243717b05147b9af2e119c1); only this report file is committed per issue.

Render: FFmpeg 9.1 zoompan push-in 1.00->1.12, 372 frames, scale 2160x3840 pre-zoom,
s=1080x1920 fps=30; Pillow radial glow sprite r=90*z px at centre following zoom transform
(848z-540(z-1), 701z-960(z-1)), alpha pulse 0.35->0.85->0.35 period 1.2 s; libass ASS
PlayRes 1080x1920 Alignment 2 MarginL/R 90 MarginV 140, Noto Sans Arabic Bold 54,
pop-in 0.92->1.00/0.18 s, logical-order UTF-8; audio from ep1.mp4 0-12.4 s AAC-LC 48 kHz stereo 112 kb/s.
Encode: H.264 High yuv420p bt709 ~4.2 Mb/s.

ffprobe: duration 12.400000 s, 1080x1920, 30 fps, h264 High yuv420p, aac LC. PASS format/segment math (5x12.4-4x0.5=60.000).
Frame MD5: t+0.5 994963146aeeaf4df3d042247d949b8d; t+6 a0d8b66553e88ece386e7d709f47eb19; t+11.5 7376020d0c258834fa82392bd7d7f346 — all differ (camera/glow evidence only).
Glow QA: sprite centre tracks earbud by construction; t+6 grab shows blue-white glow at earbud, radius ~95 px, no chin spill. PASS (visual grab).
Caption QA: ASS line connected RTL, no tofu at t+6; BUT scene1.jpg already carries a baked caption, so rendered frame shows baked caption + ASS caption duplicated — REPAIR for integrator: use clean scene image or drop ASS layer.
Voice: silencedetect noise=-35dB d=0.15 on ep1.mp4: onset 1.055 s, offset 7.083 s; caption in 1.05/out 7.08, offset <0.01 s PASS. Transcript not verified (no ASR run) — not-measured.
Loudness: loudnorm measure input_i -17.67 LUFS, input_tp -3.19 dBTP — outside -16±1 target, REPAIR (needs loudnorm double-pass in final assembly; segment audio unnormalized).
Character motion: REPAIR (honest scope) — zoompan camera motion only, no character articulation; needs Dash HyperFrames 0.10.78/media.generate_video/cutout. HyperFrames not installed here, no install made. Nanolize BLOCKED.
— Agent 15
