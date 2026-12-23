# Bash `wc` Command - Count Lines, Words and Characters

The `wc` (word count) command counts lines, words and bytes in a file.

## Example data

```bash
printf 'Bash is a shell.\nIt runs commands.\nIt runs scripts too.\n' > 008_notes.txt;
```

## Basic usage

```bash
wc <filename>;
```

```bash
wc 008_notes.txt
# 3 11 56 008_notes.txt
```

The columns are lines, words and bytes.

## Count one thing

- `-l` — lines (the most common).
- `-w` — words.
- `-c` — bytes.
- `-m` — characters (differs from `-c` for non-ASCII text).

```bash
wc -l 008_notes.txt
# 3 008_notes.txt
```

## Multiple files

`wc` counts each file and adds a total:

```bash
wc -l 007_logfile.txt 008_notes.txt
# 10 007_logfile.txt
#  3 008_notes.txt
# 13 total
```

## Count piped output

Read from stdin to get just the number, without the filename:

```bash
wc -l < 008_notes.txt
# 3
```

**Remember:** `wc -l` at the end of a pipe counts lines, e.g. `grep "apple" file | wc -l`.

Reference: [GNU Coreutils: wc](https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html).
