# Workspace: {{WORKSPACE_NAME}}

The contract for this workspace. Always loaded, so it stays under 100 lines.

## Load order

Read `STATUS.md` and this file at the start of every session. Read `WORKSPACE.md` when starting work or when the scope of a change is in question. Read `kb/index.md` before searching the knowledge base, then open at most one `kb/` page per question — never read pages speculatively.

`adr/` and `kb/` are created on demand: `adr/` when a decision needs more than one line of reasoning, `kb/` when a lesson does not belong to a single repository.

## Operations

| repository | build | test | run |
|---|---|---|---|
| `<repo>` | `<fill>` | `<fill>` | `<fill>` |

One row per repository in this workspace. An unknown cell is filled the first time the command is needed, taken from the repository's own `AGENTS.md`, manifest or `Makefile` — never guessed, never copied from a sibling repository.

## Invariants

- One owner per dependency and lockfile. Only the owner edits it; everyone else asks first.
- An accepted `adr/*` is immutable. To change a decision, write a new ADR and mark the old one superseded; never edit the accepted file.
- No page is added to `kb/` without a row in `kb/index.md`.
- No `kb/` page exceeds 150 lines, `AGENTS.md` 100, `kb/index.md` 40.
- Run git from the repository directory, never from the workspace root: the root is not a repository, and git there acts on the parent project instead of the repository you meant.

## Workspace tooling

`dothelp workspaces` has the reference. Inside a workspace:

- Free: `wsstatus`, `wsdoctor`, `wsown`, `wsadr`, `wslock`, `wsunlock`.
- `wsadd` only once the repository is written into `WORKSPACE.md` and the reason into `STATUS.md`.
- Never `wsnew` or `wsgo`: they leave this epic.
- Decisions go through `wsadr`; never write an `adr/` file by hand.

## Repository map

| repository | what lives there |
|---|---|
| `<repo>` | `<fill>` |

## Promotion rule

A lesson that holds for a whole repository belongs in that repository's own `AGENTS.md`. Move it there and delete it from `kb/`: keeping both copies guarantees they diverge within weeks, and the copy the next session reads is the stale one.
