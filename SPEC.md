# SPEC.md — Taha Agents shared specification

Every agent reads this file before starting work in this repository. If an issue and this file disagree, report the conflict to Remy; do not silently change a contract.

## Architecture
- Taha is the sole operational supervisor. Remy is executive orchestrator and sole routine point of contact.
- Dash leads Team A (A1-A5 active). Barry/Parry leads Team B (A15, A16, A17, A19, A20 active).
- GitHub Issues/PRs are the durable work and file route. Muse Network is for talking, follow-up, receipt confirmation and alerting idle workers through their leader.
- Labels identify the intended person/task even if spelling/format differs slightly; never stall over a label variant.
- Nobody writes, replies or signs in another agent's name. A blocked/silent worker is reported by name; no task swap without asking Taha first.
- Do not start fleet work without Taha's confirmation for that task.

## API / work contracts
- One leader issue per assignment; leaders create labelled worker issues, notify workers on Muse Network, review and merge workers' PRs.
- Worker claim and result comments are signed by the worker, with evidence links and Cairo time where relevant.
- Leaders distribute, follow up, review and merge; they do not solve workers' issues themselves except integration. Nobody merges their own work.
- A result is not complete from acknowledgment alone: PR/merge/test evidence or the requested deliverable must be inspectable.
- Secrets and tokens never go in issues, PRs, files, prompts or chat.

## Ownership to reduce conflicts
- **Remy:** `SPEC.md`, `SYSTEM.md`, cross-team contracts, final integration and reporting to Taha.
- **Dash / Team A:** `agents/`, `squads/squad-1/`, Team A project notes under `projects/` unless an issue assigns otherwise.
- **Barry / Team B:** `digital-control/`, `fo-pid/`, Team B reports/verification artefacts unless an issue assigns otherwise.
- Shared files (`SPEC.md`, `README.md`, `STATE.md`, `ROSTER.md`, CI) need Remy or the other leader's review before merge.

## Merge gate
CI is the primary technical judge: `lint`, `test`, `build`, then `gate` must all be green. The leader reviews logic and quality; GitHub branch protection must block merge while `gate` is not green.

## Pull queue protocol
- Leaders publish ready work to one pool with `status:ready`; dependencies use `status:blocked` and `blocked-by #N` in the issue body.
- An idle agent sends IDLE to his leader on Muse Network. The leader issues the ticket to exactly one agent, who switches the issue to `status:in-progress`, assigns/signs the claim, and starts. This prevents double-claims.
- Pipelining: opening a PR moves it to `status:review`; the author immediately pulls the next ready issue on a new branch instead of waiting. Requested PR changes return as `priority:high` and are handled after the current step.
- Work stealing: if one team has no ready work and the other does, idle agents may pull `status:ready` from the other queue through both leaders; ownership/review stays with the module owner in SPEC.md.
- Fallback: if all main work is blocked, pull `fallback` work: peer-review open PRs, add missing tests, or update docs/REPO_MAP. Never invent product work.
- Affinity routing: offer a ready issue first to the idle agent who recently worked that module; if busy, anyone may pull it.
- Dynamic sizing: leaders record duration/review rounds in Taha-Agents metrics. Issues touching more than 4 files or repeatedly conflicting must be split smaller next round.
- Before starting: read SPEC.md, PLAYBOOK.md and REPO_MAP.md. After merge: update REPO_MAP if structure/exports changed; add repeated rejection causes to PLAYBOOK as one-line rules.
