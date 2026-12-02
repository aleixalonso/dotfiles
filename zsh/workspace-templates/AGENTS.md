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

The command reference lives in `README.md` and is reachable with `dothelp ws`. What follows is the part that binds you.

- Always allowed: `wsstatus` to see what is going on, `wsdoctor` to diagnose, `wsown` to read the ownership table before touching a file and to set an owner when you take a repository, `wsadr` to record a decision, `wslock` and `wsunlock` to claim or release the workspace.
- Record every decision with `wsadr`, never by hand: it allocates the number and appends the row in `DECISIONS.md`, and a hand-written file bypasses both.
- Add a repository only as the mechanical step of a scope change you have already written down: write the repository into `WORKSPACE.md` and the reason into `STATUS.md` first, then run `wsadd <repo> <branch>`, which appends the matching `## Repositories` row itself. Adding a repository without recording the scope change first is forbidden — `WORKSPACE.md` is the scope, and silent scope creep is the failure this guards against.
- Never run `wsnew` or `wsgo`. They change which epic you are in, and scope changes are written down before they are executed; the workspace is the boundary, and an agent that leaves it is working on something nobody asked for.

## Repository map

| repository | what lives there |
|---|---|
| `<repo>` | `<fill>` |

## Promotion rule

A lesson that holds for a whole repository belongs in that repository's own `AGENTS.md`. Move it there and delete it from `kb/`: keeping both copies guarantees they diverge within weeks, and the copy the next session reads is the stale one.
