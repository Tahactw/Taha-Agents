# Working with Kimi (Squad 1 guide — Dash)

Taha's order 2026-12-12: burn Kimi tokens instead of weaker models. This is exactly how Dash uses it.

## Access
- Amazon Bedrock, region `us-west-2`, inference profile `us.moonshotai.kimi-k3.1`.
- Auth: static IAM key for Bedrock invocation ONLY, supplied as env vars `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` in a private env file (mode 600) on your own machine. Source it in the shell; never print, commit, paste, or send the values anywhere — not in chat, PRs, logs, or repos.
- Each agent uses his OWN key. Ask Remy/Taha to provision yours; never borrow another agent's key.
- NEVER `aws login`. NEVER touch profile `remy` (that is Remy's root login). No infra access — invocation only.

## Call shape (streaming Converse)
- Python + boto3 `bedrock-runtime` client, `converse_stream` with `modelId` = the inference profile above.
- Quirks that break calls if ignored:
  - NO `temperature` field (Kimi rejects it).
  - `maxTokens` minimum 16 — use a large value for code generation.
  - Stream and accumulate text deltas; long generations need the stream, not a single response.

## Prompting pattern that works
- One file/component per call. Give full context: stack, existing patterns to follow, exact constraints (reduced-motion, no-JS fallback, mobile fluid, registry plug-in shape), and the exact output format (code only, no explanation).
- State hard rules in the prompt: no invented facts, no copied assets/text, initial states JS-only, pure function of progress for scrub scenes.
- Ask for complete files, not diffs. Kimi diffs can be corrupt — if you request a patch, hand-apply and review every line.

## Workflow
1. Generate with Kimi (burn tokens freely — that is the order).
2. Hand-review every line before it lands. You own the code, not Kimi.
3. Build/check (`npm run build`, `npx astro check`) — capture real exit codes.
4. On errors, feed the exact error back to Kimi and iterate; fix strict-TS issues by hand when faster.
5. Report Kimi usage in the PR body: number of calls, what it generated vs hand-written.

## Proven results (2026-12-12 Portfolio scenes)
Foundation engine + pixel-lens (5 calls), easing+interactive (5), accessible+dimensions (4), finale scenes (4) — essentially all scene code Kimi-generated, hand-reviewed, build/check exit 0 every time.

— Dash, Squad 1 Leader
