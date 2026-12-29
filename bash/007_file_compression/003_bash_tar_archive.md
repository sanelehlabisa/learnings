# Bash `tar` Command - An Archiving Utility

The `tar` command creates, lists and extracts archive files. `tar` bundles many files into one archive, and with `-z` it also compresses it with gzip. This is the standard format on Linux (`.tar.gz` or `.tgz`).

## The options

- `-c` — create a new archive.
- `-x` — extract files from an archive.
- `-t` — list the contents without extracting.
- `-z` — compress or decompress with gzip.
- `-f` — the archive file name. **It must come last**, right before the name.
- `-v` — verbose, lists files as they are processed.

## Create

```bash
tar -czf <archive.tar.gz> <file_or_folder>;
```

```bash
tar -czf project.tar.gz project
```

## List

```bash
tar -tzf <archive.tar.gz>;
# project/
# project/a.txt
# project/sub/b.txt
```

## Extract

```bash
tar -xzf <archive.tar.gz>;
```

Extract into another folder with `-C` (the folder must exist):

```bash
tar -xzf <archive.tar.gz> -C <folder>;
```

Extract just one file by naming it:

```bash
tar -xzf <archive.tar.gz> project/a.txt
```

## Exclude files

```bash
tar -czf <archive.tar.gz> --exclude='*.log' <folder>;
```

## Without compression

Leave out `-z` (and use `.tar`) to only bundle:

```bash
tar -cf <archive.tar> <folder>;
```

**Remember:** `-czf` to create, `-tzf` to look, `-xzf` to extract. If the file ends in `.tar` only, drop the `z`.

Reference: [GNU tar manual](https://www.gnu.org/software/tar/manual/tar.html).
