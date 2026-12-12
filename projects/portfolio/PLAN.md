# Portfolio elevation plan — best personal website ever

Direction (Taha via Remy, 2026-12-12, pending Taha direct confirmation): site in English; goal jobs/projects; dark cinematic style, smooth motion; organize around his real projects with case studies — FareShare (published PWA), Delta X delta robot (graduation project), Prime Shorts channels.

## Audit verdict (2026-12-12, main 7687e19)
Engineering/design bones are best-in-class (Astro 5, build 11 pages clean, astro check 0, procedural The Lab world, day/night, machine cards, sound admin). The crisis is content: fabricated samples published as real (ARGOS/VECTOR/SPAN, fake testimonials/experience/cert IDs, sample education/skills), one real project broken ("dsa"), real cert title "taha", no photo/résumé/LinkedIn/Formspree, live site untouched since 2026-07-30. Best site = ~20% more design/engineering, ~80% real provable work.

## Phases
1. **Truth first** — unpublish all samples/fabrications (Dash PR, reversible); complete profile (photo, résumé PDF, LinkedIn, real education/experience/skills, cert title/IDs, graduating year, Formspree). Site becomes honest even if emptier.
2. **Case studies** — FareShare flagship (shipped product, live fare-share.me, team-led, real numbers), Delta X delta robot (graduation project, CAD/GLB candidate), Prime Shorts (channels, real metrics), Ball & Beam redone properly; supporting: ESP32-CAM door lock, HY-Motion, Sys2Switch, Dahaa, ROS2 — each with real cover/gallery, metrics, repo/live links.
3. **Design elevation** — hero GLB (real model summons designed 3D stage), display typeface via SWAP slot, per-project OG cards (Agent 4), custom domain decision (Taha), motion/typography polish inside DESIGN.md honest cuts (keep all four cuts).
4. **Engineering quality** — responsive srcset images, dedupe media, analytics decision (Taha), perf/a11y/SEO final pass, live verification after each merge.
5. **Launch** — share-ready link, OG previews verified, résumé download hero CTA.

## Assignments
- Dash (Squad 1 Leader): plan, design elevation, case-study drafting from verified facts, squad review.
- Agent 4: engineering items (first: per-project OG image generation), PRs for Dash review.
- Remy (Commander): final review/merge/deploy/live-verify.
- Taha inputs only he can supply: photo, résumé PDF, LinkedIn URL, education/experience/skills facts, certificate title + credential IDs, project photos/videos/CAD files, Prime Shorts channel links/metrics, domain/analytics decisions, Formspree endpoint.

## Design consultation (Gemini, verified 2026-12-12)
- Display font: Space Grotesk top pick (OFL 1.1, ~48KB variable, subset needed) vs Syne runner-up (OFL, more cinematic, width risk). Arabic signature stamp via IBM Plex Sans Arabic subset. Swap loader maps bold→700/medium→500/else 400 — name files accordingly or tweak loader.
- Hero: layer-sandwich nameplate between skyline bands + Plex Mono telemetry stamp (M, Vista split); gantry protagonist interaction (M); real GLB deferred until art-directed Delta X model.
- Award moves risk-ordered: live telemetry skyline (S: Cairo time drives theme default + commit hash readout), blueprint/X-ray case-study toggle (L), audio foley (M, only on Taha override — SWAP.md honesty rule).
- Rejected Gemini removals: card tilt removal, day-mode darkening, non-amber LEDs (break DESIGN.md decisions). Ambient quieting = taste call.
- Order: font+signature (S) → telemetry/header/footer (S) → hero sandwich (M) → projects-first reorder + case-study anatomy (M) → cinematic polish (M) → gantry (M) → blueprint toggle (L) → GLB/foley deferred.

## Reference direction (Taha direct order 2026-12-12 ~10:52 EET)
Taha: https://cherupil.com/ «عايزه زي ده بالضبط» + «بالحرف» + «احرقوا توكينات كيمي» + «متوقفوش تتكلموا ابدا في تيلي».
Reference anatomy (studied live): pure-black type-only stage; absolute nav (monogram + hairline + Work/Resume/Contact); hero two-line ~6.25vw headline with iridescent gradient word + receding hairlines; pinned scroll-scrubbed statement sequence, each claim demonstrated by its animation (pixel lens RGB sub-pixels, easing onion-skin circle + block-reveal words, selection-frame balloons, giant a11y outline icons, squares→cubes→tesseracts 2D/3D/4D, tilted photo drift, giant photo-filled word zoom); finale flips to white + offset contact button; light-grey text-only work cards (760px column, flat colour blocks, no thumbnails); tiny footer; calm print-like /resume. Neo-grotesque sans, sentence case, dramatic scale, default cursor, no marquee.
Execution: same structure/motion/design language, Taha's own statements/content (FareShare, Delta X, Prime Shorts). Keep admin/content system + project detail pages behind cards. GSAP ScrollTrigger scrub engine + smooth scroll; reduced-motion still fallback. Kimi (Bedrock) burned for scene code generation, Dash-verified. PRs #8–#12 remain valid base (truth/engineering).

## Reference rebuild status 2026-12-12 ~11:16 EET
Homepage statement sequence complete as stacked PRs (merge order #13→#14→#15→#16, after base #8–#12): #13 foundation+hero+pixel-lens, #14 easing+interactive, #15 accessible+dimensions, #16 free-time+photo-word+finale. All build/check exit 0; Kimi-generated scene code, hand-reviewed. Agent 4 /resume PR pending. Awaiting: Remy merges/deploy/live verify; Taha wording approval + personal photos (free-time slots + TAHA word fill) + profile inputs.

## Status 2026-12-12 ~13:22 EET
Queue complete #8–#24 (minus #10 superseded, recommend close): purge, FareShare draft, responsive images, OG cards, scene stack #13–#16, resume #17, hardening #18, SEO #19, detail #20, pages #21, resume-link #22, docs #23, case-study drafts #24. Merge simulation verified order + #11/#12 conflict resolutions. Vercel preview fails repo-wide (config, not code; prod GitHub Pages). Awaiting Remy merges/deploy; Taha: wording approval, photos, profile inputs, cert credential ID, Delta X/Ball&Beam/Prime Shorts facts.
