# Bash `du` Command - File Space Usage

The `du` command estimates file space usage. It is helpful for finding out how much space files and directories take up.

## Human-readable: `-h`

Without options, `du` lists every directory in 1K blocks. Use `-h` for `K`, `M` and `G`:

```bash
du -h
# 12K	./a/sub
# 36K	./a
# 8.0K	./b
# 48K	.
```

## Total only: `-s`

The most common form. It prints one total for each item given:

```bash
du -sh a
# 36K	a

du -sh *
# 36K	a
# 8.0K	b
```

## Limit depth: `--max-depth`

Show totals for the directory and its first level only (`-d 1` is the short form):

```bash
du -h --max-depth=1
# 36K	./a
# 8.0K	./b
# 48K	.
```

## Find the biggest items

Sort by size, largest first:

```bash
du -h --max-depth=1 | sort -rh | head
# 48K	.
# 36K	./a
# 8.0K	./b
```

## Useful options

- `-a` — include files, not just directories.
- `-c` — add a grand total line at the end.

**Remember:** `df` shows space per file system, `du` shows space per directory.

Reference: [GNU Coreutils: du](https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html).
