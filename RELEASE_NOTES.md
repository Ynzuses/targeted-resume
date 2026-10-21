# v1.0.0 — Targeted Resume

Evidence-based company resumes and research CVs selected by intended reader, contribution evidence and application requirements.

This is the group's first stable release. For internships, graduate recruitment, talent registrations, research assistant roles, direct professor or laboratory outreach, and early-career research CVs. Identify the intended reader before selecting evidence and contributions.

## Included in this release

- `targeted-resume`

Install members by task; other groups are optional companions. Text planning needs no dedicated runtime library. The read-only PDF checker uses Python 3.10+; layout checks use the group-root requirements-layout.txt. Prepare DOCX authoring, PDF conversion, and native applications according to the available environment.

## Installation

```sh
npx skills@1.7.4 add https://github.com/Ynzuses/targeted-resume/tree/v1.0.0 --skill "*" --agent codex
```

Project scope is the default. Add `--global` for user-wide use or select one member with `--skill <skill-name>`. Check Node/npm/Git and existing installations first. See the [installation guide](INSTALL.md) for complete setup, dependencies, and removal.

## Migration

Read [MIGRATION.md](MIGRATION.md) before upgrading. Existing tags and versions retain their identities. Upgrading does not automatically remove old installations, install companion groups, or migrate local settings. `1.0.0` marks the first stable contract; internal review rounds are not public version numbers.

## Validation and limits

Do not invent experience or outcomes. Automatic file checks do not replace visual review; preparing application materials and submitting them are separate actions. See [VALIDATION.md](VALIDATION.md) for applicable structural, script, and entrypoint checks. Static checks do not guarantee future agent invocation, native application acceptance, or an external connection.

## Downloads and checksums

Custom assets: `targeted-resume-1.0.0.zip` and `targeted-resume-1.0.0.zip.sha256`. The extracted ZIP contains per-file `SHA256SUMS` and `RELEASE_MANIFEST.json`. GitHub's automatic Source code archives come from the tagged tree and have different packaging bytes and generated inventories.

Use `Get-FileHash <zip-path> -Algorithm SHA256` on Windows, `shasum -a 256 <zip-path>` on macOS, or `sha256sum <zip-path>` on Linux, then compare the companion checksum. Signatures, platform listings, and native application acceptance are reported only when actually completed.

Copyright 2026 Ynzuses. [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for retained terms.

## Feedback and contributions

Use GitHub Issues for synthetic reproductions and installation feedback. See [CONTRIBUTING.md](CONTRIBUTING.md) for changes and validation expectations.
