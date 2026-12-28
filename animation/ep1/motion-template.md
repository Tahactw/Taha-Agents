# animation-ep1-B r4 — locked motion template (repaired per A16 review 8123181022)

Motion lead / tool owner: Barry (Team B). Tool: FFmpeg 9.1 (+ Pillow 10.2.0 frame compositing). Integrator: A19. Coordinate with Dash (HyperFrames 0.10.78 holder) through Remy.

## Locked output format (verified from ep1.mp4, ffprobe)
- 1080x1920 vertical 9:16, 30 fps, 60.000 s total, 5 scenes, nominal boundaries 0/12/24/36/48/60 s
- Video H.264 High, yuv420p, bt709, ~4.2 Mb/s; Audio AAC-LC 48 kHz stereo ~112 kb/s
- ep1.mp4 metadata: hyperframes_version=0.10.78 (Dash output evidence)

## Motion — honest scope (repair 1)
- FFmpeg zoompan is static-image camera motion, NOT real character articulation. Frame-MD5 difference proves camera/glow movement only and must never be reported as character-motion PASS.
- Locked fallback motion: zoompan push-in 1.00 -> 1.12 over each scene (s=1080x1920, fps=30), alternate pan direction per scene; foreground glow/overlay parallax opposite at 0.5x rate; caption pop-in (scale 0.92 -> 1.00, 0.18 s).
- Character-layer motion (mouth/eyes/hands/head) requires a holder tool (Dash HyperFrames 0.10.78 or media.generate_video) or an alpha character cutout supplied per scene; if a cutout is supplied, animate it translate/scale on the same locked timing and composite over the panning background. Until then every scene verdict stays REPAIR on real fast character motion — this template does not close that repair.
- Proof per scene: frame MD5 at t+0.5s != t+6s != t+11.5s (camera/glow evidence only, labelled as such).

## Transitions — exact duration math (repair 2)
- Render each scene segment 12.400 s. Four xfades of 0.500 s overlap: total = 5 x 12.400 - 4 x 0.500 = 62.000 - 2.000 = 60.000 s exactly. No padding needed.
- xfade offsets: 11.900, 23.800, 35.700, 47.600 s. Integrator verifies ffprobe duration 60.000 +/- 0.034 s (one frame) and 1800 frames.

## Earbud glow — locked coordinates (repair 5)
- Pulse: alpha 0.35 -> 0.85 -> 0.35, 1.2 s period, never static; Pillow radial-gradient sprite, radius 90 px at 1080x1920.
- Glow centre in output pixels at scene start (zoom 1.00), measured from sceneN.jpg (cover-crop to 9:16 for scenes 2/4):
  - Scene 1: (848, 701) blue-white
  - Scene 2: (994, 720) red
  - Scene 3: (740, 701) red
  - Scene 4: (835, 720) green
  - Scene 5: (286, 1584) none/off — earbud on table, no glow pulse (story beat)
- The sprite must follow the same zoompan transform as the background (centre scales/translates with zoom and pan, radius scales with zoom); a fixed screen-space sprite is a FAIL. QA: glow centre within 30 px of the earbud at t+0.5/6/11.5 s frame grabs, no spill onto chin/face beyond the 90 px radius.

## Captions — locked safe area, font, shaping (repair 3)
- Burned via libass ASS: PlayResX 1080, PlayResY 1920, Alignment 2 (bottom-centre), MarginL 90, MarginR 90, MarginV 140 => text box max width 900 px, x in [90, 990], baseline zone y >= 1500. No glyph may touch x < 60 or x > 1020 in rendered frames (scene2 ep1 clipping must not recur).
- Font: Noto Sans Arabic Bold (verified installed in Barry/A16/A19/A20 environments via fc-list), FontSize 54, white primary, dark outline 3, shadow 1, max 2 lines, wrap at word boundaries; shrink to 48 before allowing a third line, never widen margins.
- Arabic shaping: supply logical-order UTF-8 text only — do NOT pre-shape, reverse, or insert presentation forms; libass (FriBidi + HarfBuzz) does bidi/shaping. QA on rendered frames: letters connected correctly, RTL order correct, no tofu/disconnected glyphs.

## Voice — locked boundaries and loudness (repair 4)
- Segment boundaries (nominal): scene 1 0-12 s, scene 2 12-24 s, scene 3 24-36 s, scene 4 36-48 s, scene 5 48-60 s. Caption in/out locked to the actual voice onset/offset inside each segment, measured with ffmpeg silencedetect (noise=-35dB, d=0.15); caption-vs-voice offset < 0.300 s, reported numerically per scene.
- Script lines to QA against (from scene captions; if voice differs, report exact transcript diff, do not force PASS):
  1. اليوم حصلت على سماعة لا تترجم اللغات.. بل تترجم الحقيقة
  2. ألف مبروك على الترقية! / الترجمة: أنا لا أطيق نجاحك، وأتمنى لو فشلت
  3. حقك عليّ، كنت مشغول وما قدرت أسأل / الترجمة: لم أتذكرك إلا لأنني أحتاج منك مصلحة
  4. تأخرت اليوم.. أكيد تعبان، ارتاح شوية / الترجمة: لا يوجد كذب هنا.. مستعد أن يعطيك عمره دون مقابل
  5. لا تبحث عن الحقيقة في كلمات الغرباء.. تمسّك بمن يحبك بصدق دون أقنعة
- Loudness: integrated -16 LUFS +/- 1 LU (loudnorm double-pass, measured printout in integrator report), true peak <= -1.5 dBTP, per-scene integrated loudness within 2 LU of each other, no clipping (astats peak < 0 dBFS). Voice mux AAC-LC 48 kHz stereo.

## Distribution r4
- A15 scene 1 (#51), A16 scene 2 (#52), A17 scene 3 (#53), A19 scene 4 (#54) + integrator (#61), A20 scene 5 (#55)
- Each worker: scene motion/QA with this locked template only, own QA file animation/ep1/qa/sceneN-aNN.md, signed Cairo claim, PR, signed result
- Integrator A19: assemble 5 x 12.400 s segments, xfade offsets above, captions/voice mux, loudnorm evidence, final ffprobe + frame-MD5 proof, PASS/repair report
- Exclusions: no editing Dash ep1.mp4/scenes, no sim, Nanolize blocked, no external installs
