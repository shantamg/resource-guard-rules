# Resource Guard rules

Install a shared block of Gate instructions in Claude Code and Codex user configuration. The installer needs Python 3.9 or later. Gate and its hooks are installed separately. Check that the commands in the rule block match your installation before using it.

## Install or refresh

Review `rule-block.md`, then run this command from the repository root.

```sh
python3 add-rules.py < rule-block.md
```

The installer looks for `.claude` and `.codex` in your home directory. It skips missing directories. In each existing directory it updates the marked section of `CLAUDE.md` or `AGENTS.md`, respectively, or appends the block when absent. It creates the file if needed. Use only trusted directories and regular files. Check for unmatched markers before installing.

For an existing file the installer saves a sibling with the suffix `.before-resource-gate` unless that backup already exists. Later runs keep the first backup. Review the difference before restoring so you keep subsequent edits. To undo a new installation, remove the marked block including its two marker lines.

## Test

The tests use temporary home directories. On hosts with Gate, run the suite through Gate.

```sh
gate run 'python3 -m unittest discover -s tests -v'
```

On a machine without Gate, run the Python command directly.
