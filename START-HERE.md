# START-HERE
Entry point for any AI agent working in this folder.
To have your AI tool load it automatically, copy it to the file name your tool reads (e.g. `AGENTS.md`, `CLAUDE.md`).

Read in this order:
1. `10_rulebook/charter.md`
2. `10_rulebook/glossary.md`: terms used across the rulebook
3. `10_rulebook/60_roles/index.md`: who does what
4. The `## Brief` of every part in `10_rulebook/<volume>/*.md`
5. The `## Core` of the parts your card lists in `rules`
6. Area rules: `30_workspace/<area>/rules.md`, if any
7. Project definition: `30_workspace/30_projects/<category>/<project>/definition.md`
8. Your card: `20_shared/20_work/cards/<id>_<name>.md`

Lower levels only add to or narrow higher ones. Write progress into the card's State, not only the chat.
