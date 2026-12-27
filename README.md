<p align="center"><img src="assets/ark-mark.svg" width="96" alt="ARK mark"></p>

# ARK

**Architecture for Reusable Knowledge**

An open, portable Markdown framework and personal knowledge-base template for people and AI agents. Organize personal knowledge by domain for Scull-compatible navigation and use COBRA conventions when agents operate under domain-based governance.

Start with a question you expect to ask again. *What am I trying to achieve? Why did we make that decision? Where do we keep the numbers?* Give the answer one home and link to it from wherever you need it.

## Start with one message

Send one of these to Grok Bot or another agent that can read the repository. Replace the brackets with your own details.

**Create a private vault**

> Use https://github.com/Stickbuilt-Labs/ARK and follow SETUP.md. Set up a [personal or team] knowledge base in [private repository or folder]. Check for an existing source first. Show me the plan before writing, then verify the approved setup.

**Review an existing vault**

> Use https://github.com/Stickbuilt-Labs/ARK and follow COMPATIBILITY.md. Review [repository or folder] read-only. Can a new agent find [a goal or decision] and tell where to update it? Show evidence, gaps and the smallest useful fixes. Keep my layout. Make no changes.

**Using [COBRA](https://github.com/Stickbuilt-Labs/cobra)?** Add this to either request.

> Also check the knowledge base references for [domain] in [manifest location]. Show me what the domain can reach and propose any missing references separately. Leave permissions and governance unchanged.

An agent can follow the Markdown directly or use the optional [ARK bootstrap skill](skills/ark-bootstrap/SKILL.md). If the agent cannot reach GitHub, give it the instructions and relevant starter files directly.

## Choose a starting point

| | Use it for | What you get |
| --- | --- | --- |
| [Domain-first personal vault](architectures/personal-domains/README.md) | Recommended for a new personal vault, including Scull | Top-level domain indexes, nested fitness and cross-domain registers |
| [Classic personal vault](architectures/personal/README.md) | Knowledge you carry across projects and conversations | Goals, areas of life, projects and people |
| [Team Vault](architectures/team/README.md) | Knowledge shared across one or more areas of responsibility | Domains, goals, decisions and runbooks |

Each folder stands on its own. Copy it into a private location or adopt just the parts you need in an existing vault. Both include an index, blank registers and instructions for agents.

**[Set up a vault](SETUP.md)** · [Review compatibility](COMPATIBILITY.md) · [Connect a COBRA domain](COBRA.md) · [Scull compatibility](SCULL.md) · [Read the conventions](CONVENTIONS.md)

## Try it with an agent

Once your agent has permission to edit your personal vault, try this.

> Add a goal to teach my first workshop by October. I haven't picked a topic yet. Show me where you saved it.

The agent can record that goal immediately. Once you choose a project, link it to the goal. See [how the workshop moves from a personal goal to a team decision](examples/first-workshop.md).

## Improving ARK

Keep real records in your own vault. When a change works well, explain the problem with a fictional example and bring the reusable part back to ARK. See the [research questions](RESEARCH.md) for topics still open.
