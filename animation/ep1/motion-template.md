# animation-ep1-B r4 — locked motion template

Motion lead / tool owner: Barry (Team B). Tool: FFmpeg 9.1 (+ Pillow 10.2.0 frame compositing). Integrator: A19. Coordinate with Dash (HyperFrames 0.10.78 holder) through Remy.

## Locked output format (verified from ep1.mp4, ffprobe)
- 1080x1920 vertical 9:16, 30 fps, 60.000 s total, 5 scenes x 12.000 s
- Video H.264 High, yuv420p, bt709, ~4.2 Mb/s; Audio AAC-LC 48 kHz stereo ~112 kb/s
- ep1.mp4 metadata: hyperframes_version=0.10.78 (Dash output evidence)

## Locked motion (real frame-to-frame movement, no static holds)
- Base: zoompan slow push-in 1.00 -> 1.08 over each 12 s scene (s=1080x1920, fps=30), alternate pan direction per scene for parallax feel
- Parallax: foreground glow/overlay layer moves opposite at 0.5x rate
- Earbud glow: pulsing overlay, alpha 0.35 -> 0.85 -> 0.35, 1.2 s period, never static; glow sprite generated with Pillow radial gradient
- Scene transitions: xfade 0.5 s between scenes, no hard static cuts
- Proof required per scene: frame MD5 at t+0.5s != t+6s != t+11.5s (motion evidence)

## Captions / voice timing
- Arabic captions burned via libass, bottom safe area (y >= 1500), white bold, dark outline, max 2 lines
- Caption in/out locked to voice segment boundaries per scene script; voice mux AAC 48 kHz, loudness matched across scenes
- QA per scene: caption text matches script, timing offset < 0.3 s, voice intelligible, no clipping

## Distribution r4
- A15 scene 1 (#51), A16 scene 2 (#52), A17 scene 3 (#53), A19 scene 4 (#54) + integrator, A20 scene 5 (#55)
- Each worker: scene motion/QA with this locked template only, own QA file animation/ep1/qa/sceneN-aNN.md, signed Cairo claim, PR, signed result
- Integrator A19: assemble 5 scene segments, xfade, captions/voice mux, final ffprobe + frame-MD5 proof, PASS/repair report
- Exclusions: no editing Dash ep1.mp4/scenes, no sim, Nanolize blocked, no external installs
