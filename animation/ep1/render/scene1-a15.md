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

## Repair addendum (review 8123313430)
1. Exact render command: base pipe `ffmpeg -loop 1 -i scene1.jpg -vf "scale=2160:3840,zoompan=z='1+0.12*on/371':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=372:s=1080x1920:fps=30,ass=scene1.ass" -frames:v 372 -f rawvideo -pix_fmt rgb24 -` -> Pillow 10.2 per-frame glow composite (radial sprite, alpha 0.35+0.5*(0.5-0.5*cos(2*pi*t/1.2)), centre (848z-540(z-1),701z-960(z-1)), r=90z, z=1+0.12*i/371) -> `ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -ss 0 -t 12.4 -i ep1.mp4 -map 0:v -map 1:a -c:v libx264 -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -b:v 4.2M -c:a aac -ar 48000 -ac 2 -b:a 112k -t 12.4 scene1-segment.mp4`. ASS style/event as in report body (Dialogue 1.05-7.08, pop-in tags). Segment availability: LOCAL-ONLY, not in repo (own-file rule); integrator A19 handoff BLOCKED/REPAIR until Barry authorizes segment upload or A19 reproduces from command above (deterministic settings; SHA-256 in report header).
2. Parallax: REPAIR — no separate foreground layer; glow follows zoom transform (same-direction), 0.5x opposite parallax NOT implemented (no alpha cutout supplied). Not silent: marked REPAIR.
3. Glow centre (computed from transform, earbud anchor 848,701 at z=1): t+0.5 z=1.0049 centre (849.5,699.7) r=90.4; t+6 z=1.0582 centre (865.9,685.9) r=95.2 (grab-verified at earbud); t+11.5 z=1.1116 centre (882.4,672.1) r=100.0. Centre error vs transformed anchor = 0 px by construction; independent pixel measurement at 0.5/11.5 not-measured.
4. Caption glyph bounds: ASS MarginL/R 90, max width 900 -> glyphs within x [90,990] by style, inside [60,1020] criterion; t+6 grab confirms ASS line inside margins, no tofu. Baked-caption duplication REPAIR stands.
5. Loudness reconcile: report -17.67 LUFS/-3.19 dBTP measured on rendered segment (AAC re-encode); Barry source ep1.mp4 0-12.4 measured -18.00/-3.05 — difference from AAC re-encode/trim boundaries. Command: `ffmpeg -i scene1-segment.mp4 -af loudnorm=print_format=json -f null -`. astats peak -3.19 dBFS (<0 PASS, no clipping). REPAIR outside -16+-1 stands; loudnorm double-pass owed in assembly.

## Repair addendum 2 (review 8123396181)
1. Exact ASS file verbatim:
```
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans Arabic,54,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,3,1,2,90,90,140,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:01.05,0:00:07.08,Default,,0,0,0,,{\fscx92\fscy92\t(0,180,\fscx100\fscy100)}اليوم حصلت على سماعة لا تترجم اللغات.. بل تترجم الحقيقة
```
Exact Pillow composite (per frame i in 0..371, t=i/30, z=1+0.12*i/371):
```python
cx,cy=848*z-540*(z-1),701*z-960*(z-1); r=int(90*z); sz=2*r
alpha=0.35+0.5*(0.5-0.5*math.cos(2*math.pi*t/1.2))
spr=Image.new("RGBA",(sz,sz),(0,0,0,0)); d=ImageDraw.Draw(spr)
for rr in range(r,0,-4):
    a=int(255*alpha*(1-rr/r)**2); d.ellipse([r-rr,r-rr,r+rr,r+rr],fill=(180,220,255,a))
x0,y0=int(cx-r),int(cy-r)
region=img.crop((x0,y0,x0+sz,y0+sz)).convert("RGBA")
img.paste(Image.alpha_composite(region,spr).convert("RGB"),(x0,y0))
```
Frame indexing: raw rgb24 frames read sequentially from base pipe, written to encoder pipe; no frame drops (372 frames).
Integrator handoff remains BLOCKED/REPAIR (local-only segment) until reproduction proven or upload authorised.
2. Measured ASS glyph bounds: rendered ASS-only on black 1080x1920, frame at 2 s, threshold L>80: x-min 212, x-max 866, y 1740-1770 — inside x[60,1020] PASS. Duplication REPAIR stands.
3. astats: command `ffmpeg -i scene1-segment.mp4 -af astats=metadata=1 -f null -`, measured Peak level -3.188772 dBFS (<0 PASS). Distinct from loudnorm input_tp -3.19 dBTP. Loudness REPAIR outside -16+-1 stands.
