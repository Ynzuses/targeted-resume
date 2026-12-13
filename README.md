# Targeted Resume

Evidence-based company resumes and research CVs selected by intended reader, contribution evidence and application requirements.

For internships, graduate recruitment, talent registrations, research assistant roles, direct professor or laboratory outreach, and early-career research CVs. Identify the intended reader before selecting evidence and contributions.

## Included Skills

| Skill | Purpose |
| --- | --- |
| [targeted-resume](targeted-resume/SKILL.md) | Company resumes and professor/lab research CVs, with evidence-based contribution, layout checks and application-state separation. |

## Install with skills.sh

Run this from the project where you want to use the group:

```sh
npx skills@1.7.4 add https://github.com/Ynzuses/targeted-resume/tree/v1.0.2 --skill "*" --agent codex
npx skills@1.7.4 add https://github.com/Ynzuses/targeted-resume/tree/v1.0.2 --skill "*" --agent claude-code
```

Each line selects every member for one agent (Codex or Claude Code) and defaults to the current project. Add `--list` to inspect available members or `--global` for user-wide installation. Use `--skill <skill-name>` to select one member, or choose another supported target such as `--agent claude-code`. Keep the first installation interactive so you can review its destination. Use `--copy` if symbolic links are unavailable.

See **[INSTALL.md](INSTALL.md)** for prerequisites, pinned versions, individual installation, discovery paths, dependencies, updates, and removal. Verify discovery and an actual invocation in the target agent after installing the files.

## Example requests

> Use $targeted-resume to organize a company resume from this job description and my experience evidence. Flag unsupported or uncertain details.

> Use $targeted-resume to prepare a research CV for contacting a professor, distinguishing team outcomes, my contributions, and demonstrated research skills.

These are requests to an agent. Codex supports explicit `$skill-name` invocation; Claude Code invokes a Skill by name through its Skill tool or `/skill-name`; other agents use their own invocation interface.

## Requirements and scope

Text planning needs no dedicated runtime library. The read-only PDF checker uses Python 3.10+; layout checks use the group-root requirements-layout.txt. Prepare DOCX authoring, PDF conversion, and native applications according to the available environment.

Do not invent experience or outcomes. Automatic file checks do not replace visual review; preparing application materials and submitting them are separate actions.

## Versions, support, and license

`1.0.0` is this group's first stable contract. Read [MIGRATION.md](MIGRATION.md) before replacing an older installation and [RELEASE_NOTES.md](RELEASE_NOTES.md) for this release. Compatibility and verification limits are documented in [STABILITY.md](STABILITY.md) and [VALIDATION.md](VALIDATION.md).

Optional companion groups: `office-authoring-suite`, `voice-preserving-writing`. They are independent distributions and are not installed with this group. When reporting a problem, include agent/CLI versions, reproducible steps, errors, and a synthetic example. Remove credentials, personal data, and unpublished material.

Copyright 2026 Ynzuses. [Apache-2.0](LICENSE). See [NOTICE](NOTICE) and [PROVENANCE.md](PROVENANCE.md) for attribution and retained component terms.

For proposed changes and reproducible reports, see [CONTRIBUTING.md](CONTRIBUTING.md).
