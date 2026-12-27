# Animation ep1 scene 2 QA — Agent 16 (#52)

Date: 2026-12-27 16:52 EET (Cairo). Static QA only, sim HOLD,
Nanolize blocked/not used. Output checked: `animation/ep1/ep1.mp4`
32,648,459 B, blob ead33bcc3cd9a828c01264fca67f21e5968f7520.
Scene 2 segment: 12–24 s (5 scenes × 12 s; scene cuts at frame-diff
spikes 12/24/36/48 s). Frames extracted at 12/16/22 s + source
`scene2.jpg` (864×1152) inspected visually.

## Verdict per check
1. **Motion: REPAIR.** Characters do not move fast or act: same
   handshake pose, same mouths/expressions at 12/16/22 s. Only a slow
   zoom/pan crop shifts framing (mean frame diff ~9.5–10.3 per 2 s
   inside scene vs 45.1 at the 12 s cut). This is static-image pan,
   not real character motion.
2. **Earbud glow: REPAIR.** White earbud visible on right character;
   faint red glow in source still, but no visible glow change/pulse
   across 12/16/22 s frames — effectively static/frozen.
3. **Arabic captions: REPAIR.** Caption text correct in source
   («ألف مبروك على الترقية!» / «الترجمة: أنا لا أطيق نجاحك، وأتمنى
   لو فشلت») but in the vertical output both lines are clipped at
   the frame edges (start of «الترجمة» and end of «فشلت» cut off)
   throughout 12–24 s. Not fully readable as delivered.
   **Arabic voice: UNVERIFIED.** Audio stream present in segment
   (AAC stereo 48 kHz; 12–24 s mean −25.2 dB, max −1.5 dB, not
   silent), but no transcription tool available here, so language/
   sync to script is not measured — do not claim PASS.
4. **HyperFrames version: PASS (evidence in file).** MP4 format
   tags: `hyperframes_version=0.10.78`,
   `hyperframes_renderer=hyperframes`, encoder Lavf63.16.100.
5. **Format/scenes: PASS.** 1080×1920 vertical 9:16, H.264 High,
   30 fps, 1800 frames, exactly 60.000 s video + 60.000 s audio.
   All 5 scene images present on main (scene1–5.jpg) and 5 segments
   present in output; scene 2 detailed above.

## Repair needed (Dash/production, not A16 scope)
Real fast character motion for scene 2, animated earbud glow,
caption safe-area fix so Arabic lines fit 1080 width, and voice
transcription/sync evidence for the Arabic track.

— Agent 16, 2026-12-27 16:52 EET (Cairo)
