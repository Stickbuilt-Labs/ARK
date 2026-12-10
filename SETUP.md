# Set up a vault

## Starting fresh

1. Choose the [personal](architectures/personal/README.md) or [team](architectures/team/README.md) starter.
2. Copy the contents of that folder into a new private location. Keep the relative paths intact. Open its `README.md` as the index.
3. In a personal vault, write down one outcome you want. In a team vault, enter the first domain, its owner and the knowledge base it uses.
4. Review the local `AGENTS.md`. Set read and write access in your storage provider and agent tools before connecting an agent.

From a local checkout of ARK, this example creates a new personal vault. Change `personal` to `team` for the other starter. The copy runs only if the destination is new.

```sh
mkdir "$HOME/my-vault" && cp -R architectures/personal/. "$HOME/my-vault/"
```

A plain folder works. You can put it under version control later. Keep private records out of the framework checkout.

## Using an existing knowledge base

Start with a single question that is hard to answer today. Find the authoritative record and add a link from your index. If the record is missing, copy the smallest useful table or convention. Merge agent instructions by hand to preserve existing rules.

For a team, decide whether the domain can use the current knowledge base. Create a separate vault when the audience or access boundary calls for one.

## Check the result

Ask someone else or a new agent session to find the record using the index. Can they tell where to update it and which details are unknown? Ask them to cite the source. If they find two versions of the same fact, choose one home and link to it from the other location.
