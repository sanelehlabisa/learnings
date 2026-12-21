# Bash `grep` Command - Search Text using Patterns

The `grep` command finds specific text in large files or across many files. It prints every line that matches a pattern.

## Example data

Create a file with two lines:

```bash
printf '%s\n' "A shell is a text-based interface that lets you talk to your computer." "There are different types of shells. Bash (Bourne Again SHell)" > 001_my_file.txt
```

## Basic usage

Search for a pattern in a file:

```bash
grep '<pattern>' <filename>;
```

```bash
grep 'Bash' 001_my_file.txt
# There are different types of shells. Bash (Bourne Again SHell)
```

By default, `grep` is case-sensitive.

## Ignore case: `-i`

The `-i` option lets you search without worrying about case sensitivity:

```bash
grep -i '<pattern>' <filename>;
```

```bash
grep -i 'bash' 001_my_file.txt
# There are different types of shells. Bash (Bourne Again SHell)
```

## Search a directory: `-r`

The `-r` option searches through all files in a directory and its sub-directories:

```bash
grep -r '<pattern>' <directory>;
```

```bash
grep -r 'Bash' .
# ./001_my_file.txt:There are different types of shells. Bash (Bourne Again SHell)
```

Use `.` for the current directory. Each result is prefixed with the file it came from.

## Invert the match: `-v`

The `-v` option finds lines that do **not** match the pattern:

```bash
grep -v '<pattern>' <filename>;
```

```bash
grep -v 'Bash' 001_my_file.txt
# A shell is a text-based interface that lets you talk to your computer.
```

## Regular expressions

Regular expressions allow you to search for complex patterns. Use `-E` for extended regex:

```bash
grep -E '<expression>' <filename>;
```

```bash
grep -E '^A|\)$' 001_my_file.txt
# A shell is a text-based interface that lets you talk to your computer.
# There are different types of shells. Bash (Bourne Again SHell)
```

- `^` — start of a line.
- `$` — end of a line.
- `|` — either pattern (needs `-E`).
- `\)` — a literal `)`.

## Useful extras

- `-n` — show line numbers.
- `-c` — count matching lines instead of printing them.

```bash
grep -n 'shell' 001_my_file.txt
# 1:A shell is a text-based interface that lets you talk to your computer.
# 2:There are different types of shells. Bash (Bourne Again SHell)

grep -c 'shell' 001_my_file.txt
# 2
```

**Remember:** quote your pattern (`'...'`) so the shell does not interpret special characters.

Reference: [GNU grep manual](https://www.gnu.org/software/grep/manual/grep.html).
