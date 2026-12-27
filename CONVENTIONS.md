# Shared conventions

## Where knowledge lives

| Term | Meaning |
| --- | --- |
| Knowledge base | The body of knowledge a person or group relies on, including references to other systems. |
| Vault | A bounded collection of files with an index, an audience and access rules. |
| Repository | A versioned place to store files. A vault can live in a repository or in an ordinary folder. |
| Domain | A scope of responsibility with an owner. Several domains can use the same knowledge base. |

For a domain-first personal vault, make enduring areas discoverable as top-level Markdown folders with their own indexes. See [Scull compatibility](SCULL.md). A cross-domain register or UI surface is not automatically a COBRA domain; governance and permissions remain independent.

Give each domain one clear starting point. Its index can point to records in several tools. Grant access at the source. A link or an instruction file cannot enforce permissions.

For [COBRA domains](COBRA.md), name at least one knowledge base in each domain's own manifest. Reuse a shared index when its scope fits. A personal vault works on its own without a domain or manifest.

## What belongs where

| If you have… | Record it as… | Keep it useful by… |
| --- | --- | --- |
| An option you might pursue | Idea | Stating the open question |
| An outcome you want | Goal | Naming what success would look like when known |
| A bounded effort to reach an outcome | Project | Linking it to the goal |
| A specific action | Task | Tracking it in the work system |
| A choice that affects future work | Decision | Preserving the reason and evidence of approval |
| A procedure someone can repeat | Runbook | Recording how to check the result |
| Repeated observations | Measurements | Keeping dates, values and units in a table and linking to it |

A single goal can have several projects. One project can also serve several goals. A completed task or project alone says little about whether the outcome was achieved.

## Capturing a goal

A declared outcome is enough. Start with `status = active` and `archived = false`. Leave unknown dates, owners and plans blank.

Use one status at a time. Choose `waiting` for a dependency, `parked` for a deliberate pause, `done` for success or `abandoned` when the intent ends. Return to `active` when pursuit resumes.

Archive controls visibility independently. A completed goal can stay visible. For a review of current commitments, select unarchived goals with status `active` or `waiting`. A plain Markdown register shows all rows unless a reader or tool filters them.

## Keeping one source of truth

- Search for an existing record before adding another. Update it in place and link to it by a stable path or identifier.
- Use Markdown for context. If a database owns the team's goals, point the vault to the relevant view. If a spreadsheet owns measurements, document the units and link to the sheet.
- Distinguish a person's stated intent from an agent's suggestion. Cite the source for shared decisions. When records disagree, surface the conflict to the owner.
- Check access before linking across vaults. Even a filename can reveal private information.
