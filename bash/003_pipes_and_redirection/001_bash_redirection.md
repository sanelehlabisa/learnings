# Bash Redirection

Redirection controls where a command reads input and sends output.

- **stdin (`0`)** — input.
- **stdout (`1`)** — normal output.
- **stderr (`2`)** — error output.

## Write output: `>`

Creates a file or **overwrites** its existing contents.

```bash
echo "Hello, World!" > 001_greet.txt
cat 001_greet.txt
```

## Append output: `>>`

Adds output to the end; creates the file if missing.

```bash
echo "First line" > 001_log.txt
echo "Second line" >> 001_log.txt
cat 001_log.txt
```

## Read input: `<`

Lets a command read its input from a file.

```bash
wc -l < 001_log.txt
# 2
```

## Save errors: `2>`

Saves errors to a file; normal output still appears in the terminal.

```bash
ls 001_log.txt 001_missing.txt 2> 001_errors.txt
cat 001_errors.txt
```

Use `2>>` to append errors instead of overwriting.

## Save output and errors: `&>`

Sends both streams to the same file, overwriting its contents.

```bash
ls 001_log.txt 001_missing.txt &> 001_all.txt
cat 001_all.txt
```

## Discard output: `/dev/null`

Discards anything written to it. Choose which stream to hide:

```bash
# Hide errors only
ls 001_log.txt 001_missing.txt 2> /dev/null

# Hide normal output and errors
ls 001_log.txt 001_missing.txt &> /dev/null
```

**Remember:** `>` and `>>` redirect normal output only; errors remain separate.

Reference: [Bash redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html).