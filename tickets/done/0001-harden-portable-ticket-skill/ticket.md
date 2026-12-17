---
id: 0001
created: 2026-12-17
updated: 2026-12-17
status: done
client: general
priority: high
deadline:
depends_on: none
source: task
client_contact:
notified: n/a
completion_notified: n/a
---

# Harden and generalize the text-tickets skill

## Description
Review the skills.sh security assessment and improve the published `text-tickets` skill for use by the next agent. Preserve its zero-dependency text-ticket lifecycle and useful installed-copy improvements, remove unsafe and project-specific defaults, and verify that normal ticket management remains understandable and usable.

## Acceptance Criteria
- [x] Assess the reported credential handling, command execution, prompt injection, and dynamic execution risks against the actual source; distinguish audit claims from observed behavior.
- [x] Remove hard-coded credentials, Gmail execution examples, private agency paths, unavailable tool names, and project-specific mandates from the general skill.
- [x] Define safe boundaries for untrusted source material, safe file and Git operations, external notifications, and permission-sensitive changes.
- [x] Preserve creation, deduplication, project-local numbering, listing, updating, state transitions, working files, verification, and the existing user's proactive scoped-work workflow.
- [x] Add and run practical checks for skill metadata and the lifecycle/security requirements, including representative hostile input and no external email or credential access.
- [x] Document installation and behavior, and verify the intended installed Hermes copy is updated without losing its existing local improvements.

## Notes
- 2026-12-17: Parent monorepo ticket `tickets/done/0001-clone-text-tickets-source/` records the clone. This is a separate repository and its numbering starts at 0001.
- 2026-12-17: skills.sh Gen Agent Trust Hub reports medium-risk credential handling, shell execution, indirect prompt injection, and dynamic execution; Socket and Snyk reported pass for the older audit. Findings describe instructions and examples, not proof the skill itself executed or leaked a credential.
- 2026-12-17: The active Hermes installation at `~/code/.agents/skills/text-tickets/SKILL.md` is a separate copy with local changes that improve workflow safety and add proactive scoped-work tickets. Preserve those changes rather than overwriting them with the older source.
- 2026-12-17: The parent monorepo contains pre-existing staged submodule changes and unrelated dirty state. Do not sweep those into a commit. No email or credential use is authorized by this task.
- 2026-12-17: Rewrote the portable skill, updated README, added standard-library checks, and recorded assessment details in `research/security-review.md`.
- 2026-12-17: All six checks pass; the Agent Skills reference validator accepts the skill; skills CLI discovers it; Hermes community scanner reports SAFE. These are not a skills.sh re-audit and do not prove LLM compliance.
- 2026-12-17: Reinstalled the updated skill from the local source into `~/code/.agents/skills` via skills CLI. After independent-review follow-up, both SKILL.md files matched SHA-256 `295568c9e850d70054446fcb5a599bf23014c2cdd7e4cd9aef3ae37dff28eeec`. At local verification the parent lockfile identified the source as `./text-tickets` (local), and the new version was not yet committed.
- 2026-12-17: At local review, changes were uncommitted and unpushed. The publicly indexed skills.sh assessment is historical and may not update until the new version is published and re-audited.
- 2026-12-17: Moved doing → done after checks passed; independent skills.sh re-audit remains outside our control. A later independent review prompted additional safeguards for option/pathspec injection, unsafe attachment names, ambiguous sends, ID-reservation races, and partial state transitions; recorded in `research/security-review.md` and retested.
