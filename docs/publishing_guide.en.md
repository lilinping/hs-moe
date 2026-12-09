# HS-MoE v4.5 publishing guide

[简体中文](publishing_guide.md) · [Project home](../README.en.md) · [Report index](../report/v4.5/index.md) · [Changelog](../CHANGELOG.md) · [Release notes](../RELEASE_NOTES.md)

Package release v4.5.1 adds a research supplement and evidence review to the v4.5 English report, its original Chinese edition, the staged experimental protocol, and the versioned run-record contracts. The proposed experiments are pending. [v4.5.1 release](https://github.com/lilinping/hs-moe/releases/tag/v4.5.1) · [v4.5 release](https://github.com/lilinping/hs-moe/releases/tag/v4.5)

## Preflight

1. Inventory the package against the 14 historical paths. Compare the report sources, PDFs, existing schemas, and S0 checklists against their originals. Compare contents before removing any authorized duplicate copy ending in ` (2)`.
2. Validate both JSON Schemas and their corresponding examples. Keep a validation path for archived v4.4 records.
3. Check relative links and anchors across both languages, including reports, checklists, schemas, and issue templates.
4. Verify all five historical arXiv entries against the primary pages and both README files. Record any mismatch for the maintainer. Document the scope of new evidence and pin implementation revisions. [Evidence review](../report/v4.5/supplement/evidence.md)
5. Scan author, repository, revision, and DOI fields. Identify synthetic values in example records. Use confirmed values for public metadata and record a pending DOI as such.

## GitHub release and citation

1. Confirm the intended version and tag, public author name, repository, and authorization to commit, tag, push, and publish. Check the repository and existing tags.
2. Validate [CITATION.cff](../CITATION.cff) and prepare the approved [release notes](../RELEASE_NOTES.md).
3. Commit the approved files, create and push the authorized tag, and publish its release. Check the release page, the tagged commit, and the assets.

The maintainer completes the initial Zenodo–GitHub connection. Subsequent releases can trigger automatic archiving after the integration is enabled. For the existing v4.5 release, check for a matching record. If a standalone deposit is needed, the maintainer can deposit the existing report and link to its GitHub release. Check the files, author, and version on the archive record before adding its verified version DOI to the two README files, BibTeX, and the applicable CFF fields. A verified concept DOI can identify the project across versions.
[GitHub integration guide](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) · [Zenodo repository settings](https://zenodo.org/account/settings/github/)

## Reproduction

Start with the [English S0 checklist](S0_checklist.en.md) or [Chinese checklist](S0_checklist.md). CPU preflight uses 0 GPU·h. S0 qualification has a separate cap of 6 GPU·h.

Use the [English issue template](../.github/ISSUE_TEMPLATE/criteria_regression.en.md) or [Chinese template](../.github/ISSUE_TEMPLATE/criteria_regression.md) to record the report version, anchor, paired or repeated unit, stage, failures, missing outcomes, and boundary conditions.
