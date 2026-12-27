# Connect a COBRA domain

[COBRA](https://github.com/Stickbuilt-Labs/cobra) defines who acts, within which domain and under what authority. ARK helps organize the knowledge those people and agents use. Each works independently. Scull can present a domain-first personal vault through customizable surfaces; see [the compatibility contract](SCULL.md). Physical folder discovery is not an approved COBRA domain or agent assignment.

## Use the existing domain manifest

Each COBRA domain designates **at least one knowledge base**. Use the [domain manifest](https://github.com/Stickbuilt-Labs/cobra/blob/main/resources/templates/domain.json) and [knowledge conventions](https://github.com/Stickbuilt-Labs/cobra/blob/main/conventions/context.md#external-knowledge-bases). A private repository, a scoped wiki collection or another durable source can qualify. ARK calls an indexed collection of files a *vault*.

1. Review the active domain's approved manifest, role and scope. For an attached executor, use the references authorized by its assignment. Leave domain configuration to the responsible owner.
2. Reuse an existing source when it fits. Otherwise offer [personal or team setup](SETUP.md). Keep the knowledge base private to its authorized audience. Preserve independent recovery for organizational adoption.
3. Show the smallest proposed change to `knowledge_base_refs` in each affected private manifest. Keep valid references. Apply changes only with the required authority and approval. A vault review alone is read-only.
4. Verify the saved references from the intended role. Report what is configured, what resolves and what remains untested separately.

For example, if the approved resolver treats paths as relative to the manifest and a team vault sits in `knowledge/` beside the manifest, this fragment points to the copied index.

```json
{
  "knowledge_base_refs": ["knowledge/README.md"]
}
```

Use an approved stable identifier or location your system can resolve. Point at the actual knowledge base, never the public ARK starter. Keep credentials out of references. A link grants no permission.

### Shared and multiple sources

| Domain | Example references | Who maintains what |
| --- | --- | --- |
| Events | `["team/Home.md"]` | The coordinator owns workshop decisions. |
| Facilities | `["team/Home.md", "rooms/Index.md"]` | The same team index leads to shared decisions. Facilities owns room records in a restricted collection. |

These example manifests use the same resolver base. Declare each domain's references explicitly. Keep restricted names and details out of shared indexes. Sharing an index never gives Events access to the Facilities collection. Give each fact one authoritative home and keep live work in the work record.

## Verify the connection

- **Declared**. Check the correct approved manifest for a nonempty list of nonblank strings. Empty, blank or missing references are gaps. If the manifest cannot be inspected, mark it unknown.
- **Reachable**. In a fresh authorized session, resolve each reference with the intended role and use an in-scope question to find and cite a current record. For roles with narrower access, verify only their approved subset. Flag stale paths and distinguish untested access from a confirmed failure.
- **Scoped**. Check that the role is limited to the intended audience using approved permission evidence or a harmless fixture. Never probe real out-of-scope data. Organizational adoption also requires COBRA's [recovery evidence](https://github.com/Stickbuilt-Labs/cobra/blob/main/conventions/recoverability.md).

Report these findings per domain next to the [ARK review](COMPATIBILITY.md#report). A well-organized vault can still have a missing domain reference. A valid list alone proves neither access nor full COBRA conformance.

### Optional local check for a declaration

From a trusted ARK checkout, pass the local vault, the approved private JSON manifest and the exact reference you expect for that vault. This example uses the paths from the first fragment.

```sh
python3 tools/ark.py check "$HOME/events/knowledge" --cobra "$HOME/events/domain.json" "knowledge/README.md" --json
```

The [local checker](COMPATIBILITY.md#optional-local-check) reports `cobra_reference` as `listed`, `not_listed`, `invalid` or a file access finding. It compares strings and never follows a manifest reference. Determine the expected identifier independently from the approved storage mapping. A match cannot show that the identifier points to the supplied vault. Repeat for each domain and verify retrieval separately. Use the [COBRA kit](https://github.com/Stickbuilt-Labs/cobra/tree/main/conformance) for broader workspace checks.
