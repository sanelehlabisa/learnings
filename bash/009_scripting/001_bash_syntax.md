# Basic Bash Syntax

Bash scripts are sequences of commands executed by the Bash shell. They automate tasks and can perform complex operations.

## Basic syntax

- Comments: start with `#`, and Bash ignores them.
- Command order: commands run one after the other, from top to bottom.
- Semicolons: use `;` to run multiple commands on the same line.

## Comments

```bash
# This script prints a greeting message
echo "Hello, World!"   # a comment can also follow a command
```

## Command execution order

```bash
echo "First command"
echo "Second command"
# First command
# Second command
```

## Semicolons

```bash
echo "This is a test"; echo "This is another test"
# This is a test
# This is another test
```

## Run on success or failure

- `&&` — run the next command only if the first **succeeds**.
- `||` — run the next command only if the first **fails**.

```bash
mkdir logs && echo "created"
cd missing_dir || echo "not found"
```

## Best practices

- Use comments to explain your code.
- Choose meaningful variable names.
- Test your scripts thoroughly before using them in production.
