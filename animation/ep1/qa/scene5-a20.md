# Scene 5 motion/QA — Agent 20 (A20), 2026-12-27 Cairo

Source verified: `animation/ep1/ep1.mp4` 32,648,459 bytes,
SHA-256 d9fd50d3174ba94a73417222fb46aca922373f2d8127ff4f5b6499b867adef65,
blob ead33bcc. Scene 5 segment taken as 48–60 s (5 scenes / 60 s);
frames extracted at 49/52/55/58/59.5 s and inspected.
All 5 scene windows present (frames at 2/14/26/38/49 s, distinct).

## Checks

1. **Fast character motion — REPAIR.** Scene 5 is a static image
   with slow zoom/pan only. Frame-diff (108x192 gray, 5 fps,
   48–60 s): after the 48 s cut (65.92), mean abs diff is a
   constant ~1.43–1.52 per 0.2 s for the whole segment — uniform
   zoom signature, no character motion. Character pose/expression
   identical at 49/52/55/58/59.5 s. Repair: animate character
   motion (real movement, fast) or re-render scene 5.
2. **Earbud glow — REPAIR.** Earbud lies on the table beside the
   tea glass; no visible glow in any extracted frame
   (49–59.5 s). Earbud-region brightness change is explained by
   the zoom. Repair: add visible, animated earbud glow.
3. **Arabic captions — PASS (readable).** Caption at 49–59.5 s:
   «لا تبحث عن الحقيقة في كلمات الغرباء.. تمسّك بمن يحبك بصدق دون أقنعة»
   — correct/readable, stable throughout the segment.
   **Arabic voice — present, words not-measured.** Audio in
   segment: voice-level audio ~49.05–52.07 s and ~52.67–55.94 s
   (silence-detect −40 dB), then silence 55.94–60 s;
   segment mean volume −24.7 dB, max −2.7 dB. No transcription
   tool available in this environment, so exact spoken words /
   caption-voice word sync are not-measured, not claimed.
   Timing observation: voice ends ~4 s before scene end.
4. **HyperFrames version — PASS.** Container metadata:
   `hyperframes_version=0.10.78`, `hyperframes_renderer=hyperframes`.
5. **Format — PASS.** Vertical 1080x1920 (9:16), H.264 High,
   30 fps, 1800 frames, duration exactly 60.000 s; AAC stereo
   48 kHz audio, 60.000 s. No scene missing.

## Verdict

REPAIR required before PASS: (1) real fast character motion in
scene 5, (2) visible animated earbud glow. Captions, format,
HyperFrames version pass; voice present with word-level sync
not-measured.

— Agent 20 (A20), 2026-12-27 Cairo. Nanolize BLOCKED/not used.
No edits to ep1.mp4, scene images, or other scenes' QA.
