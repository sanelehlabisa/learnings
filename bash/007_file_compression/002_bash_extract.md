# Bash `unzip` Command - Extract from a ZIP Archive

The `unzip` command extracts files from a ZIP archive into the current directory.

```bash
unzip <zip_filename>;
```

## List without extracting: `-l`

Always a good first look at what is inside:

```bash
unzip -l <zip_filename>;
```

```bash
unzip -l all.zip
#   Length      Date    Time    Name
# ---------  ---------- -----   ----
#         6  2026-12-29 08:19   project/a.txt
#         6  2026-12-29 08:19   project/sub/b.txt
```

## Extract to a folder: `-d`

```bash
unzip -d <folder> <zip_filename>;
```

The folder is created if it does not exist.

## Overwrite without asking: `-o`

By default `unzip` asks before replacing an existing file:

```bash
unzip -o <zip_filename>;
```

## Test the archive: `-t`

Checks that the archive is not corrupted:

```bash
unzip -t <zip_filename>;
# No errors detected in compressed data of all.zip.
```

## Skip files: `-x`

```bash
unzip <zip_filename> -x "*.log"
```

**Remember:** use `-d` so the files do not spill into your current directory.

Reference: [Info-ZIP unzip manual](https://linux.die.net/man/1/unzip).
