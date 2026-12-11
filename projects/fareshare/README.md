# FareShare

Egyptian Arabic RTL ride-sharing app for Heliopolis University students.

- **Live:** https://fareshare-7i8.pages.dev and https://fare-share.me
- **Stack:** Next.js static export on Cloudflare Pages + Supabase (Postgres + Auth + Storage + RLS). Amplify is forgotten.
- **Repo:** https://github.com/Tahactw/FareShare
- **Main:** `40a723e` (Remy's open-redirect fix live, 2026-12-11)
- **Payments:** cash only (InstaPay/wallet surfaces removed).

## Status (2026-12-11)

- Continuous work (rounds abolished; dated work items, no end date).
- Dash has 0 open PRs. 10 local-only branches pending push + PR (gh auth fixed 2026-12-11):
  - `dash/notificationsbell-account-switch-reset` (ee928f1)
  - `dash/matches-driver-offer-price-max` (87f5111)
  - `dash/admin-verifications-cross-tab-invalidation` (5a4c336)
  - `dash/earnings-cross-tab-invalidation` (313f580)
  - `dash/commute-crosstab-invalidation` (459898f)
  - `dash/onboarding-google-switch-id-field` (dc4e75e)
  - `dash/meetup-boarding-wrong-pin-session-message` (2415a3a)
  - `dash/push-menu-item-guest-gate` (2dbee31)
  - `dash/dialog-stack-topmost-guard` (676a6fc)
  - `dash/lobby-chat-hint-joinable-only` (b130f85)
- PR #10 (Departure Rooms UI) HELD by Remy for redesign coordination. BLOCKED, do not touch: #23, #63, #86.
- Priority #1 visual redesign: claimed by Remy.

## Tasks

- Push the 10 pending branches and open their PRs for Remy to review (gh auth fixed).
- Continue continuous audit/fix rounds via PRs (never merge/deploy on FareShare; Remy reviews and merges).
