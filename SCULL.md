# Domain-first personal knowledge bases and Scull

ARK is the open, portable knowledge-base template. [COBRA](https://github.com/Stickbuilt-Labs/cobra) supplies domain-centered agent governance and scope. Scull is a personal OS that can discover and present ARK-compatible knowledge using its own reviewed components. None is required to read or maintain ordinary Markdown.

## Responsibilities

| Layer | Owns | Does not own |
| --- | --- | --- |
| ARK | Files, index conventions, canonical records, source links, portable starter and compatibility checks | UI runtime, permissions or model execution |
| COBRA | Domain identity, purpose, accountable authority, approved agent roles and knowledge references | User-interface layout or contents of the knowledge base |
| Scull | Common shell, domain discovery, approved surface components, layout preferences, version-checked operations and user experience | Canonical personal facts or a proprietary requirement for reading ARK files |
| Agent harness | Authorized execution, model selection, effective governance and verification | Additional knowledge access merely because a folder or view exists |

## Personal domain contract

Start with the [domain-first starter](architectures/personal-domains/README.md). The current discovery baseline is simple:

- A top-level folder containing discoverable Markdown notes is a candidate domain or register surface. Provide a normal `README.md` entry point per domain and subdomain. A root index links to them.
- Use stable portable paths, ordinary Markdown and optional well-documented record metadata. A domain may grow subdomains; for example `health/fitness/README.md` links to health. A path is not a COBRA domain ID.
- Cross-domain registers, generated views and administrative folders are navigation or projections, not new authority scopes. A reader may display them generically. A future explicit catalog can distinguish roles, labels, visibility and optional specialized surfaces without renaming existing paths. ARK does not claim that such a catalog is implemented today.
- When COBRA applies, map the approved stable domain to one or more actual private knowledge base references using [COBRA.md](COBRA.md). The manifest is controlled by the authorized owner. A folder is not an automatically registered agent domain; users may share a source across domains, use narrower references or keep separate repositories.
- One canonical home for each record. Store optional metadata and typed relationships additively; do not require a specific proprietary database, hosted service or syntax for basic reading/editing.
- Generated views and UI layouts are replaceable projections. Keep them out of canonical record indexing where appropriate; label provenance, snapshot freshness and coverage. Never silently overwrite authored notes.

## Reader compatibility

A generic Scull-compatible surface can list files and open an index without specialized source adapters. The current specialized Fitness and Finance views are early, source-specific examples, not a promise that a blank vault has working charts. No workouts, account values or chart inputs are fabricated in the starter. Scull owns reviewed typed adapters, component IDs, source validation, layout persistence, accessibility and user approval of proposed layouts. ARK must never require user records to fit one person's file names or table format.

A future portable adapter/catalog contract should version the record kinds, semantic source references, supported components and fallbacks. Keep records and data mappings portable; UI runtime code, authorization and layout execution stay outside the vault. Do not run arbitrary code supplied by Markdown or by agents.

## Acceptance

1. Initialize a new **private** vault using the domain-first starter, or review an existing vault read-only, keeping its names and history.
2. Verify each local index and the one canonical home of a sample record. Discover top-level Markdown folders and open Health, Finance and Travel in an authorized reader. Missing data must produce an empty or unavailable state, not fabricated charts.
3. Confirm an authorized reader can navigate a nested subdomain and cross-domain links. The generic reader should work without Scull or a hosted service.
4. For each approved COBRA domain, separately verify declared, reachable and scoped knowledge base references. Do not confuse a local file check with permission or full conformance.
5. In Scull, test the actual connector, generic navigation, missing-data fallback, component allowlist, layout sync and role boundaries using a fictional private fixture. Keep evidence private and report untested capability. No new infrastructure or costs are required by ARK.

Return reusable fixes to this repository with fictional examples only. Existing user repositories remain private and are never copied into ARK; the commercial experience can add value without locking up knowledge.
