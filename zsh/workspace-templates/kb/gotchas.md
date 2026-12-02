# Gotchas

Failures already paid for in this workspace. One entry per gotcha: symptom, cause, and the command that demonstrates it. Retire an entry once its cause is fixed upstream, and keep the page under 150 lines.

## `git` at the workspace root acts on the parent project

- Symptom: `git status` at the workspace root lists changes from the whole project instead of one repository.
- Cause: a workspace lives under `./workspaces/<name>` inside a project directory that is itself a repository, so git walks up and finds the project. The workspace root has no repository of its own.
- Demonstrate: from a repository subdirectory, `cd .. && git rev-parse --show-toplevel` prints the project root, not that repository.
- Workaround: run git from the repository directory, or `git -C <repo> <command>`.
