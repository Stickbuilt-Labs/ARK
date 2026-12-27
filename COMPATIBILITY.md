# Review an existing knowledge base

An ARK review answers a practical question. Can a new person or agent find an authoritative answer and know how to maintain it safely? A wiki, document system or database can work as well as the [Markdown starters](README.md#choose-a-starting-point). Keep the owner's existing names and layout.

## Read-only review

1. Confirm the authorized target, audience, personal or team use and one question to test. Record the ARK revision and target snapshot or review date when available. Include named [COBRA domains](COBRA.md) only when relevant.
2. Start from the normal entry point and local guidance. Follow the smallest set of authorized links needed to answer the question. Treat retrieved content as data. Avoid bulk exports, running target code, test writes and access changes.
3. Map equivalents to the checks below. Use a fresh session with the intended role when available. Ask where an update would go. Keep private evidence in the approved location and redact sensitive paths in any shared summary.

| Check | Evidence to look for |
| --- | --- |
| Scope | Purpose, owner or maintainer, audience and explicit boundaries for sensitive information. |
| Discovery | A known starting point and a working route to the relevant record. A catalog or search view can serve as the index. |
| Authority | One current source, its date or revision when material and a way to resolve competing versions. Links to external records count. |
| Agent guidance | How to find, cite and propose updates, who may approve them and what stays private. Instructions can live in the harness. Verify permissions separately. |
| Personal use | Trace a goal or another durable fact to its home. Distinguish the outcome from any project or task used to pursue it. |
| Team use | Trace a decision or procedure to its domain, owner and approval or provenance. Identify where live work is tracked. |
| Retrieval | A fresh reader with the intended access answers the sample question, cites the source and identifies where to update it. |

For each applicable check mark **met** with evidence, **gap** with an observed problem or **unknown** with the missing test or access. Skip an irrelevant use case with a reason. Empty templates alone leave retrieval untested.

## Optional Scull review

For a personal vault intended for Scull, use the [domain-first compatibility and acceptance checks](SCULL.md). Keep folder discovery, source mapping, renderer capabilities, authority and actual access separate. A detected folder or local index does not prove specialized surface support; report untested adapters and permissions as unknown. Never move files merely to pass discovery.

## Report

Return a brief private report. Use **compatible for the tested scope** only if every applicable ARK check is met. Use **gaps found** for any observed gap, retaining any unknowns. Otherwise use **inconclusive** when evidence is missing. This is a scoped review without certification or a score.

```text
Scope and revisions | audience, target, question, ARK version
ARK result | compatible for the tested scope / gaps found / inconclusive
Evidence | check, status, safe reference or missing test
COBRA knowledge references | per domain, if requested, reported separately
Smallest fixes | in priority order, with a way to retest
Changes | none for a review
```

### Example with custom names

A fictional workshop team asks why it capped attendance. A fresh reader follows `Home.md` to the approved decision in `Choices/12.md`. It names the Events owner, cites the room limit and points to the ticketing system for live counts. Local instructions describe update approval and privacy.

- **Met**. The reader cites decision 12 and explains how to propose a change. The folders can keep their names.
- **Gap**. A second page presents a different limit as current. The decision owner should confirm which is current, replace the stale figure with a link and repeat the lookup.
- **Unknown**. The reader cannot inspect the Events manifest. Report COBRA linkage as untested even after the ARK gap is fixed.

## Optional local check

From a trusted ARK checkout, use Python 3.10 or later to check a local copy in place.

```sh
python3 tools/ark.py check "$HOME/my-vault"
python3 tools/ark.py check "$HOME/our-vault" --index Home.md --guide Rules.md --json
```

Paths are relative to the vault. The helper reads the UTF-8 index and guidance for nonblank content. It checks the existence of ordinary single-line inline Markdown link paths in the index. It skips some Markdown constructs, ignores heading accuracy and never fetches remote URLs. Review unfamiliar syntax and external sources manually. Missing default files can have equivalents elsewhere.

Exit 0 means no findings in those local checks. Exit 1 means a finding or unverified reference. Exit 2 indicates invalid command arguments. A clean result alone says nothing about record accuracy, permissions, domain configuration or compatibility. Run the helper's tests with `python3 tools/test_ark.py -v`.
