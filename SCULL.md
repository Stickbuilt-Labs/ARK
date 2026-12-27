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
- Cross-domain registers, generated views and administrative folders are navigation or projections, not new authority scopes. A reader may display them generically. The optional Scull mapping descriptor below configures reviewed specialized surfaces without renaming existing paths. It does not declare roles, visibility permissions or agent scope.
- When COBRA applies, map the approved stable domain to one or more actual private knowledge base references using [COBRA.md](COBRA.md). The manifest is controlled by the authorized owner. A folder is not an automatically registered agent domain; users may share a source across domains, use narrower references or keep separate repositories.
- One canonical home for each record. Store optional metadata and typed relationships additively; do not require a specific proprietary database, hosted service or syntax for basic reading/editing.
- Generated views and UI layouts are replaceable projections. Keep them out of canonical record indexing where appropriate; label provenance, snapshot freshness and coverage. Never silently overwrite authored notes.

## Reader compatibility

Generic Scull-compatible surfaces list the selected authorized vault's files and open domain indexes. A blank starter needs no chart input. The optional mapping contract is separate from canonical data: a user can enable a specialized surface for any domain with a matching Markdown source. Scull owns reviewed adapters, component IDs, validation, layout persistence, accessibility and user approval of proposed layouts. Ordinary Markdown remains readable without Scull.

## Optional Scull surface mapping v1

Add a root note named `ARK-SURFACES.md` using ordinary Markdown and exactly one fenced JSON block. The object contains `version: 1` and a `surfaces` array of at most 24 mappings; an empty array explicitly opts out of charts. Example (fictional):

```json
{
  "version": 1,
  "surfaces": [
    {
      "id": "reading-progress",
      "domain": "learning",
      "label": "Reading",
      "title": "Reading progress",
      "homeLabel": "Pages read",
      "adapter": "numeric-series",
      "source": "learning/reading.md",
      "headers": ["Week", "Pages"],
      "columns": [[0, 1]],
      "unit": "pages"
    }
  ]
}
```

The fictional source note would contain exactly one Markdown table with those headers:

| Week | Pages |
| --- | ---: |
| Week 1 | 12 |
| Week 2 | 18 |

| Field | Contract |
| --- | --- |
| id | Unique stable lowercase kebab-case identifier, 1–48 characters starting with a letter; keep it to preserve saved layouts. Reserved `fitness`, `plan` and `series` IDs are valid only for their corresponding adapter. |
| domain | Exact top-level folder name; this is navigation, not COBRA authority. |
| label / title | Nonempty plain text (up to 100 characters each). |
| homeLabel | Optional Home selector label; defaults to label. |
| source | Exact relative Markdown file path within the declared domain. No hidden segments, traversal, URL, query or fragment; must appear in the authorized selected vault catalog. |
| headers | Exact ordered header texts (2–16, each 1–80 characters); exactly one matching table. |
| columns | One to eight distinct pairs of zero-based label and value column positions; no repeated indices. |
| adapter | One of the reviewed adapters below. |
| unit | Required only for numeric-series; plain nonempty text up to 24 characters. |

| Adapter | Data requirements | Reviewed block categories |
| --- | --- | --- |
| monthly-count | YYYY-MM labels, nonnegative integer counts, optional parenthesized annotations; no repeated month. Column pairs may read side-by-side records. Explicit zero is not missing. | Summary, bars, table |
| allocation-percent | One column pair; unique names, nonnegative percentages with percent sign totaling 100% within rounding tolerance. Label planned rather than current holdings when appropriate. | Summary, bars, scenario calculator, table |
| numeric-series | Unique labels and nonnegative finite numbers. State units explicitly; no inferred aggregation or conversion. | Summary, bars, table |

The descriptor is capped at 32 KiB and sources at 1,000 normalized rows. Unknown adapter versions, keys, duplicate IDs, malformed configuration and invalid columns fail closed. Missing, ambiguous, malformed or changed source data is unavailable rather than inferred. Scull verifies every read's selected repository, catalog path, revision, blob identity and access through the existing connector. An incomplete catalog must not be treated as proof that a descriptor is absent. Generic folder discovery remains available if specialized views cannot render. A complete vault without a descriptor uses generic navigation; historical Scull pilot mappings remain backwards compatible when their exact legacy sources exist.

Edit the descriptor through the existing authorized vault editor or Git and refresh the reader. Scull owns per-user saved layouts and permitted components; descriptor data cannot register code, HTML or new permissions, change account connections, grant agent authority, access another repository or write records. Keep private mapping notes and sources in the selected private knowledge base. Do not place private user examples in this repository.

## Acceptance

1. Initialize a new **private** vault using the domain-first starter, or review an existing vault read-only, keeping its names and history.
2. Verify each local index and the one canonical home of a sample record. Discover top-level Markdown folders and open Health, Finance and Travel in an authorized reader. Missing data must produce an empty or unavailable state, not fabricated charts.
3. Confirm an authorized reader can navigate a nested subdomain and cross-domain links. The generic reader should work without Scull or a hosted service.
4. For each approved COBRA domain, separately verify declared, reachable and scoped knowledge base references. Do not confuse a local file check with permission or full conformance.
5. In Scull, test the actual connector, generic navigation, missing-data fallback, component allowlist, layout sync and role boundaries using a fictional private fixture. Keep evidence private and report untested capability. No new infrastructure or costs are required by ARK.

Return reusable fixes to this repository with fictional examples only. Existing user repositories remain private and are never copied into ARK; the commercial experience can add value without locking up knowledge.
