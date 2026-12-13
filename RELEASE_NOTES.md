# v1.0.2 — Targeted Resume

Evidence-based company resumes and research CVs selected by intended reader, contribution evidence and application requirements.

This patch makes the member open its final report with anything still unresolved. Scripts, templates and schemas are unchanged from v1.0.1, and v1.0.1 remains available at its own tag.

## What changed

- **Gaps first.** `targeted-resume` opens the final report with material limitations, missing facts or evidence and decisions you must make, such as an unconfirmed claim or approval to send, before describing the deliverables.
- The [installation guide](INSTALL.md#optional-a-reporting-rule-for-every-task) shows how to add the same reporting rule to your agent's user-level instructions, so tasks that load no Skill follow it too.
- Fixed-tag links, the product tag and asset names now refer to v1.0.2.

## Included in this release

- `targeted-resume`

Install members by task; other groups are optional companions. Text planning needs no dedicated runtime library. The read-only PDF checker uses Python 3.10+; layout checks use the group-root requirements-layout.txt. Prepare DOCX authoring, PDF conversion, and native applications according to the available environment.

## Install or update

```sh
npx skills@1.7.4 add https://github.com/Ynzuses/targeted-resume/tree/v1.0.2 --skill "*" --agent codex
npx skills@1.7.4 add https://github.com/Ynzuses/targeted-resume/tree/v1.0.2 --skill "*" --agent claude-code
```

Project scope is the default. Add `--global` for user-wide use or select one member with `--skill <skill-name>`. Replace complete member directories; upgrading does not remove old copies, install companion groups or change local settings. See [MIGRATION.md](MIGRATION.md) and the [installation guide](INSTALL.md).

## Validation and limits

Do not invent experience or outcomes. Automatic file checks do not replace visual review; preparing application materials and submitting them are separate actions. See [VALIDATION.md](VALIDATION.md) for applicable structural, script, and entrypoint checks. Static checks do not guarantee future agent invocation, native application acceptance, or an external connection.

For this patch the source and an independent candidate copy were re-run with the group's regressions and official Skill validation; see [VALIDATION.md](VALIDATION.md).

## Downloads and checksums

Custom assets: `targeted-resume-1.0.2.zip` and `targeted-resume-1.0.2.zip.sha256`. The extracted ZIP contains per-file `SHA256SUMS` and `RELEASE_MANIFEST.json`. GitHub's automatic Source code archives come from the tagged tree and have different packaging bytes and generated inventories.

Use `Get-FileHash <zip-path> -Algorithm SHA256` on Windows, `shasum -a 256 <zip-path>` on macOS, or `sha256sum <zip-path>` on Linux, then compare the companion checksum. Signatures, platform listings, and native application acceptance are reported only when actually completed.

Copyright 2026 Ynzuses. [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for retained terms.

## Feedback and contributions

Use GitHub Issues for synthetic reproductions and installation feedback. See [CONTRIBUTING.md](CONTRIBUTING.md) for changes and validation expectations.
