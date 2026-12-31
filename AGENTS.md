# Editing skills and instructions

Each rule has one home. Before you add a line, ask who needs it and which change
would make it wrong. Put it where that change happens.

| Home | What belongs there |
| --- | --- |
| `t3-workflow.md` | What every agent needs in any task. It loads in every thread, so each line must earn that. |
| `skills/<name>/` | Everything about that skill: its roles, terms, steps and prompts |
| Personal instructions, outside this repository | Names, accounts, machines, private preferences |
| A project's own instructions | Commands and rules of that project |

- **Point, don't copy.** The workflow may name a skill and say when to use it. It
  never explains the skill's roles or terms. For example, the Basher exists only
  in the Theo skills.
- **Rename test:** if you renamed or removed a role inside one skill, would another
  file become wrong? Then that text is in the wrong file.
- **Write for strangers.** Keep my way of working, but make each rule work for
  someone with other tools, machines and projects. Mark my own setup as an example.
- **Move, then delete.** When a rule gets a better home, remove the old copy in the
  same PR.
