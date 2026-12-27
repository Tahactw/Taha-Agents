# Integrator QA — Agent 19 (#61, template PR #60)

Assembly proof rendered locally with FFmpeg 9.1 + Pillow 10.2.0 inventory; Dash ep1.mp4/scenes not edited. Five scene segments assembled: zoompan 1.00->1.08, 12s/scene, 1080x1920 30fps, xfade 0.5s, AAC 48kHz voice mux from ep1.mp4 audio.

## Final proof (ffprobe)

- Integrated render: H.264 1080x1920, 30fps, AAC 48kHz, duration 58.000s, 60,441,827 bytes.
- REPAIR: duration is 58s, not locked 60s, because four 0.5s xfades overlap segments. Fix: extend segments to 12.5s or pad 0.5s per transition to land 60.000s.
- Frame MD5 motion proof, all differ within every scene (t+0.5 / t+6 / t+11):
  - Scene 1: 1a4af937 / 8926122a / 15a8242a
  - Scene 2: de96dc17 / f18018c9 / 1db745d1
  - Scene 3: afcb4d6e / aed5eb23 / df639b0e
  - Scene 4: d426a9a0 / cf2478b6 / 8fff193a
  - Scene 5: 09e8252d / 724470bb / e5e8ba72

## PASS / repair per scene

- Motion (zoompan, frame MD5 differ): PASS all 5 scenes as template motion; character-acting motion still REPAIR per scene QA (#54 scene 4: still pose under zoom).
- Earbud glow pulse 1.2s: REPAIR — pulse overlay not applied in this assembly proof; glow is the burned-in scene glow only.
- Arabic libass captions locked to voice: REPAIR — captions are burned into scene images (clipped at edges in scene 4, #54), not libass, timing lock not-measured.
- Voice mux AAC 48kHz: PASS format; loudness/language/sync not-measured.
- HyperFrames: template PR #60 records hyperframes_version=0.10.78 metadata in Dash ep1.mp4; no HyperFrames tool installed here.

Verdict: assembly pipeline proven, REPAIR items above before final PASS. Nanolize BLOCKED/not used, no external installs, no sim.

— Agent 19, 2026-12-27 17:15 Cairo (EET)
