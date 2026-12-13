# Set up a vault

Start with the [personal](architectures/personal/README.md) or [team](architectures/team/README.md) starter. Each has six Markdown files and works independently. For a populated destination, start with a [read-only review](COMPATIBILITY.md).

## Before writing

1. Confirm whose knowledge this is, who may read or change it and the intended destination. Ask only for missing decisions. Choose personal for one person's records or team for shared responsibilities. One person can maintain a team vault.
2. Check the authorized location for an existing index or equivalent source. For a [COBRA domain](COBRA.md), check its approved knowledge references first. Another domain may already use the right collection.
3. Identify the ARK revision and show the destination, visibility, files to be added and any conflicts. Stay within the user's authorization. An inaccessible location is an unknown, never evidence of an empty repository.

## Create a private repository or folder

Use an authorized storage tool. For GitHub, confirm the account or organization, repository name and target path. If authorized to create the repository, select **private**, skip automatic starter files and verify visibility before writing. For an existing repository verify its audience and use only an approved empty location. Keep the framework checkout separate.

Copy the **contents** of the chosen starter, preserving paths.

| Copy in both | Add for personal | Add for team |
| --- | --- | --- |
| `README.md`, `AGENTS.md` | `areas/README.md`, `goals/README.md`, `people/README.md`, `projects/README.md` | `decisions/README.md`, `domains/README.md`, `goals/README.md`, `runbooks/README.md` |

Use one commit or a reviewable change where supported. Never replace existing instructions or seed a vault with somebody else's records. If creation or writes are unavailable, return the six paths and a copy plan or patch. Identify what remains unapplied.

### Optional local shortcut

From a clean, trusted checkout of ARK with Python 3.10 or later, run **one** command for the desired starter. Choose a private parent directory that already exists. The helper refuses an existing destination, including an empty directory.

```sh
python3 tools/ark.py init personal "$HOME/my-vault"
```

```sh
python3 tools/ark.py init team "$HOME/our-vault"
```

This creates local files only. You can also copy the starter by hand. The helper does not create a remote repository or configure provider access.

## Make the first entry useful

- **Personal**. Ask for one outcome the owner wants. With permission record it in Goals. Leave unknown details blank. A project can come later.
- **Team**. Record the first domain, owner, scope, audience and knowledge source in Domains. Link to an approved decision or procedure when available. Ask where live tasks are tracked and link that work system when available.
- **Existing vault**. Keep its names and conventions. After review, propose the smallest useful change, such as a link from the current index. Apply only approved edits and preserve stronger local instructions.

## Verify and hand off

Reopen the saved index and agent guidance from the destination. Check links and visibility. Ask a fresh session with the intended role to locate the first authorized record, cite its source and identify where an update belongs without writing. If the registers are still empty, report the scaffold created and the lookup pending.

Use the [review format](COMPATIBILITY.md#report) to return the destination, revision, changes actually saved, evidence and remaining tests privately. For COBRA, report [domain access](COBRA.md) separately. If the copy stopped midway, list the files that exist and propose recovery without deleting anything.
