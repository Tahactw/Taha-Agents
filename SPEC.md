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
