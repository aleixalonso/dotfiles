# Dotfiles

Personal macOS terminal configuration managed from a single dotfiles repository.

## Repository layout

The installer infers link targets from the repository structure instead of using a fixed list.

- Hidden files map to `$HOME`
- Non-hidden config files map to `$HOME/.config`
- Nested directories are preserved

Current repo contents:

- `Brewfile` → Homebrew package manifest used during install
- `Brewfile.apps` → optional macOS apps installed with `--apps`
- `vscode/settings.json` → shared VS Code-compatible settings linked to both `~/Library/Application Support/Code/User/settings.json` and `~/Library/Application Support/Cursor/User/settings.json`
- `Library/Application Support/Cursor/User/keybindings.json` → `~/Library/Application Support/Cursor/User/keybindings.json`
- `bootstrap.sh` → sets up dotfiles and accepts `--apps` and `--macos`
- `macos.sh` → applies personal macOS defaults
- `zsh/.zshenv` → `~/.zshenv`
- `zsh/.zprofile` → `~/.zprofile`
- `zsh/.zshrc` → `~/.zshrc`
- `zsh/.zsh_functions` → `~/.zsh_functions`
- `bin/repofmt` → `~/.local/bin/repofmt`
- `git/.gitconfig` → `~/.gitconfig`
- `git/.gitignore_global` → `~/.gitignore_global`
- `agents/skills/` → shared agent skills linked into `~/.agents/skills`, `~/.claude/skills`, and `~/.codex/skills`; upstream sources tracked in `agents/skills/SOURCES.md`
- `codex/AGENTS.md` → `~/.codex/AGENTS.md`
- `codex/RTK.md` → `~/.codex/RTK.md`
- `codex/config.toml` → portable keys deep-merged into `~/.codex/config.toml` (not symlinked)
- `claude/CLAUDE.md` → `~/.claude/CLAUDE.md`
- `claude/RTK.md` → `~/.claude/RTK.md`
- `claude/settings.json` → `~/.claude/settings.json`
- `claude/statusline-command.sh` → `~/.claude/statusline-command.sh`
- `starship/starship.toml` → `~/.config/starship.toml`
- `zellij/config.kdl` → `~/.config/zellij/config.kdl`
- `ghostty/config` → `~/.config/ghostty/config`

## Install

```bash
git clone https://github.com/aleixalonso/dotfiles.git ~/.dotfiles
cd ~/.dotfiles
./bootstrap.sh
```

Or, if you already use GitHub over SSH:

```bash
git clone git@github.com:aleixalonso/dotfiles.git ~/.dotfiles
cd ~/.dotfiles
./bootstrap.sh
```

If the installer says a directory in your home folder exists but is not writable, it was likely created with `sudo` during an earlier attempt. Fix ownership, then rerun:

```bash
sudo chown -R "$USER":"$(id -gn)" "$HOME/.cache" "$HOME/.config" "$HOME/.local"
./bootstrap.sh
```

Then reload your shell:

```bash
source ~/.zshrc
```

## What `install.sh` does

- Installs Homebrew if it is missing
- Installs Homebrew packages declared in `Brewfile` without upgrading already-installed packages
- Installs the current Node.js LTS with `fnm` when no default is configured yet
- Installs RTK integration when the required CLIs are available
- Creates required directories automatically
- Creates symlinks for the config files found in the repo
- Links shared agent skills into `~/.agents/skills`, `~/.claude/skills`, and `~/.codex/skills`
- Links `vscode/settings.json` into both VS Code and Cursor
- Deep-merges every key from `codex/config.toml` (such as `tui.status_line`) into `~/.codex/config.toml`, leaving machine-local settings, secrets, and Codex's own writes untouched (requires `python3` >= 3.11 for `tomllib`; skipped with a warning otherwise)
- Sets **Approve for me** as the default for new local Codex sessions, with automatic review of eligible approval requests and the workspace-write sandbox
- Installs executables from `bin/` into `~/.local/bin`
- Replaces incorrect symlinks safely
- Backs up existing real files using a `.backup` suffix
- Can be run multiple times safely

## Agent integrations

### Frontend design and review

- Use `frontend-design` to build a new interface or explore a new visual direction for an existing one.
- Use `ui-ux-review` to review a project or check a UI change before shipping. The skill uses *Refactoring UI* and Nielsen's usability heuristics to assess visible hierarchy, behavior, and shared design patterns. A review returns prioritized findings. Ask for fixes when you want edits.

### Download a property listing

Use `$real-estate-downloader <listing-url>` to save gallery photos and high-resolution listing screenshots. The default destination is a property folder under `~/Downloads`. Specify a folder or request photos only to narrow the output.

For headless captures on Linux or macOS, follow the [Python and Chromium setup](agents/skills/real-estate-downloader/SKILL.md#choose-the-runtime). On macOS you can also use Safari and Swift. Sites that block headless access may require a browser export.

### Shared skills on a VPS

Run these commands as the user that runs Hermes, Codex CLI, or OpenCode:

```bash
git clone https://github.com/aleixalonso/dotfiles.git ~/.dotfiles
cd ~/.dotfiles
./install.sh --skills-only
```

This links `~/.agents/skills` to the checkout's `agents/skills` directory. Codex CLI and OpenCode discover skills there. If that path already contains a real directory, the installer moves it to a numbered or unnumbered `skills.backup` sibling first.

For Hermes, add the shared directory to `skills.external_dirs` in the active profile's `config.yaml` (default `~/.hermes/config.yaml`). Keep any existing entries:

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
```

Run `hermes skills list` and look for `grill-with-docs`. After pushing skill changes, run `git -C ~/.dotfiles pull --ff-only` on the VPS. The link picks up added, updated, and removed skills. Start a fresh agent session to use the updated catalog.

### RTK

- RTK instructions are linked into both `~/.codex/RTK.md` and `~/.claude/RTK.md`
- RTK is installed through Homebrew from `Brewfile`
- Claude uses `rtk hook claude` through `claude/settings.json`

## Bootstrap

Run the base setup with:

```bash
./bootstrap.sh
```

To also apply macOS defaults during bootstrap:

```bash
./bootstrap.sh --macos
```

Add `--apps` to install the desktop apps. You can combine it with `--macos` in either order.

```bash
./bootstrap.sh --apps
./bootstrap.sh --apps --macos
```

## Homebrew Bundle

The current `Brewfile` includes the packages already used by this repo:

- `zellij`
- `starship`
- `zsh-autosuggestions`
- `zsh-syntax-highlighting`
- `fzf`
- `fnm`
- `rtk`
- `font-jetbrains-mono-nerd-font`

With `--apps`, Homebrew Bundle installs AppCleaner, Bitwarden, Ghostty, Maccy, Tailscale, and VS Code as casks. It also installs the official WireGuard app from the Mac App Store. Sign in to the App Store before running setup if you need to install WireGuard.

## Updating

```bash
cd ~/.dotfiles
git pull
./bootstrap.sh
```

## Git shortcuts

Git aliases live in `git/.gitconfig`; shell functions live in `zsh/.zsh_functions`.

### Aliases

#### Status and history

- `git st` → short branch-aware status
- `git lg` → graph log with refs, one commit per line
- `git last` → show the latest commit with changed files

#### Branches and sync

- `git br` → list branches by most recent commit
- `git co <branch>` → checkout a branch or path
- `git sw <branch>` → switch branches
- `git up` → pull with rebase and autostash

#### Commit edits

- `git amend` → amend the latest commit without changing its message
- `git uncommit` → move the latest commit back into staged changes
- `git unstage <path>` → unstage files

### Functions

#### Branches and updates

- `gbnew <new-branch> [base=main]` → fetch `origin/<base>`, then create the new branch in the current worktree
- `gbgo` → pick a local branch interactively with `fzf` and switch to it; shows branch descriptions when set
- `gbrm [branch]` → remove a local branch with `git branch -d`; with no argument, pick one interactively with `fzf`
- `gbdesc [branch=current]` → edit a local branch description
- `gup <branch>` → switch to a branch and update it with `git up`
- `grebase [-i] <branch>` → update the target branch, switch back, then rebase the current branch onto it
- `gmerge <branch>` → update the target branch, switch back, then merge it into the current branch

#### Worktrees

- `gwl` → list Git worktrees
- `gwnew [branch] [base=main]` → create or jump to a sibling worktree for a branch; with no argument, pick a local branch interactively with `fzf`; new worktrees copy local `.env*` files and install Node dependencies in discovered project directories when a lockfile identifies the package manager
- `gwgo [branch-or-path]` → jump to a worktree; with no argument, pick one interactively with `fzf`
- `gwrm [path]` → remove a Git worktree; with no argument, pick one interactively with `fzf`

Example worktree flow:

```bash
gwnew feature/login
# enters a new ../current-repo-feature-login worktree
# if feature/login exists, it uses that branch
# otherwise it creates feature/login from origin/main
# new worktrees copy local .env* files and run pnpm/yarn/bun/npm install in discovered project directories with lockfiles

gwl
gwgo
gwrm
```

#### Multi-repository workspaces

- `wsnew <workspace>` → create `./workspaces/<workspace>` with shared AI context files, `adr/`, and `kb/`, then enter it
- `wsadd [repository] [branch] [base=main]` → add a direct child repository as a worktree in the current workspace; with no repository, pick one interactively with `fzf`
- `wsown <repo> [owner] [paths...]` → show ownership or set a repository owner and paths in `STATUS.md`
- `wslock [reason...]` → lock workspace worktrees with their owner, date, and optional reason
- `wsunlock` → unlock workspace worktrees that are locked
- `wsadr <title>` → create a numbered ADR and add it to `DECISIONS.md`
- `wsgo [workspace]` → jump to a workspace in the current project; with no argument, pick one interactively with `fzf`
- `wslist` → list workspaces in the current project
- `wsstatus` → show repository status, owner and lock columns, next step, verification, and detailed Git status for repositories with changes
- `wsst` → shorthand for `wsstatus`
- `wsdoctor` → report workspace repository, lock, branch, knowledge base, and line budget findings with fix commands

`wsnew` renders the workspace context from `zsh/workspace-templates/`. The files split into a small always-loaded contract and an indexed knowledge base:

| file | role | read |
|---|---|---|
| `STATUS.md` | mutable head: current state, next step, blockers, ownership, verification | every session |
| `AGENTS.md` | contract: load order, per-repository commands, invariants, repository map | every session |
| `WORKSPACE.md` | objective, scope, non-goals, acceptance criteria, repository table | when starting, or when the scope of a change is in question |
| `DECISIONS.md` | one line per decision, indexing `adr/` | when a decision is in play |
| `kb/index.md` | index of the `kb/` pages | before searching the knowledge base |
| `kb/gotchas.md`, `kb/_inbox.md` | failures already paid for; raw capture | at most one page per question |

`wsnew` creates `adr/` and `kb/`: `adr/` keeps one immutable record per decision (context, options, decision, consequences), and `kb/` keeps indexed pages under a line budget so the files read every session stay small. Launch the coding agent from the workspace root so it reads the contract and can reach every repository.

`STATUS.md` carries the ownership table (which repository and paths each owner may change, dependency and lockfiles included) and the verification table (check, command, last green date), so a second session knows what it may touch and how to prove a change still works.

Example workspace flow from a directory containing multiple repositories:

```bash
cd ~/work/aleix
wsnew EPIC-100-login
# enters ~/work/aleix/workspaces/EPIC-100-login

wsadd backend feature/BE-101-login-api
wsadd frontend feature/FE-102-login-screen
wsadd admin feature/ADM-103-session-controls

wsstatus
wsgo
```

#### Stash

- `gsl` → list Git stashes
- `gsm <message>` → stash tracked and untracked changes with a message
- `gsa` → pick a stash with `fzf` and apply it
- `gsp` → pick a stash with `fzf` and pop it
- `gss` → pick a stash with `fzf` and show its patch
- `gsd` → pick a stash with `fzf` and drop it after confirmation

## Shell utilities

### Command discovery

- `dothelp` → list the custom Git aliases, shell functions, and utilities documented in this README, wrapping descriptions to the current terminal width
- `dothelp <query>` → filter the command catalog by command, category, or description
- `dothelp --pick` → browse the command catalog interactively with `fzf`

### macOS sleep

- `keepawake [command ...]` → temporarily disables sleep with `pmset disablesleep 1`, runs the command or waits until `Ctrl-C`, then restores the previous `SleepDisabled` value
- `keepawake --status` → show whether `SleepDisabled` is currently enabled
- `keepawake --on` → enable `SleepDisabled`
- `keepawake --off` → disable `SleepDisabled`
- `keepawake --setup` → allow passwordless `pmset disablesleep` toggles; optional, since the default behavior uses normal `sudo`

Examples:

```bash
keepawake
keepawake codex
keepawake caffeinate -dimsu codex
keepawake --status
```

### Repo formatting

- `repofmt` → detect Biome, Prettier, and ESLint in the current Git repo and format changed files before staging
- `repofmt path/to/file.ts` → format specific files instead of the repo's current modified and untracked files
- `repofmt --staged` → format staged files and re-stage them, which is useful for repo-local Git hooks
- `repofmt --all` → format all tracked files in the current repo
- ESLint runs files with their nearest config, which supports monorepos with package-level ESLint configs.

## macOS defaults

Apply the tracked macOS preferences with:

```bash
./macos.sh
```

## Notes

- Edit the files in this repo directly and rerun `./install.sh`
- `bootstrap.sh` is the main entry point. Use `--apps` to install desktop apps and `--macos` to apply macOS defaults.
- Zsh is split by responsibility: `.zshenv` for environment, `.zprofile` for login shell setup, `.zshrc` for interactive shell behavior
- `~/.zshrc.local` is sourced at the end of `~/.zshrc` if it exists, which is useful for machine-local or company-specific shell functions you do not want to track here
- Git uses `~/.gitignore_global` for personal global ignores; the repo's own `.gitignore` is only for this repository
- Existing backups are preserved; repeated runs create numbered backups when needed
- `install.sh` is tracked as executable, so `chmod +x install.sh` should not be needed after cloning

Example:

```bash
cat > ~/.zshrc.local <<'EOF'
# company-only shell setup
source "$HOME/path/to/company-zsh-functions.sh"
EOF
```

## Per-directory AWS profile switching

`direnv` is hooked into zsh (`zsh/.zshrc`), so any `.envrc` file is loaded automatically when you `cd` into the directory (or any subdirectory) and unloaded when you leave. This is what switches the AWS profile between work contexts — the dotfiles only wire up direnv; the actual profile mapping lives in per-workspace `.envrc` files outside this repo.

The profile itself must exist in the standard AWS config files:

- `~/.aws/credentials` — `[some-profile]` block with `aws_access_key_id` / `aws_secret_access_key`
- `~/.aws/config` — `[profile some-profile]` block with `region` (and any other profile settings)

Then set it up once per workspace root:

```bash
cd ~/some-workspace
echo 'export AWS_PROFILE=some-profile' > .envrc
direnv allow
```

Starship then shows the active profile in the prompt (`starship/starship.toml`). Run `direnv allow` again after editing an `.envrc`, since direnv re-prompts on every change for safety.
