# Bash `head` Command - Display the Beginning of a File

The `head` command displays the first part of files. By default it shows the first 10 lines.

## Example data

```bash
printf 'line %02d\n' {1..10} > 007_logfile.txt;
```

## First lines: `-n`

```bash
head -n <num> <filename>;
```

```bash
head -n 3 007_logfile.txt
# line 01
# line 02
# line 03
```

## First bytes: `-c`

```bash
head -c 7 007_logfile.txt
# line 01
```

## Multiple files: `-q`

With more than one file, `head` prints a header for each. `-q` hides them.

```bash
head -n 1 007_logfile.txt 008_notes.txt
# ==> 007_logfile.txt <==
# line 01
#
# ==> 008_notes.txt <==
# Bash is a shell.

head -q -n 1 007_logfile.txt 008_notes.txt
# line 01
# Bash is a shell.
```

**Remember:** `head` shows the start of a file and `tail` shows the end.

Reference: [GNU Coreutils: head](https://www.gnu.org/software/coreutils/manual/html_node/head-invocation.html).
