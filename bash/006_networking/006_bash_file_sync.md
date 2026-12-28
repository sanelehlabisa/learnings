# Bash `rsync` Command - Remote File Copying

The `rsync` command efficiently copies and synchronizes files. It checks the timestamp and size of files, so it only transfers what changed. It works locally and over SSH.

```bash
rsync <source> <user>@<hostname>:<path>;
```

## The usual form: `-avz`

- `-a` — archive mode. Copies directories recursively and preserves permissions, times and symbolic links.
- `-v` — verbose, lists the files being transferred.
- `-z` — compress data during the transfer.

```bash
rsync -avz <source> <user>@<hostname>:<path>;
```

Running it again transfers nothing if nothing changed:

```bash
rsync -av src/ dst/
# sending incremental file list
# a.txt
# sub/
# sub/b.txt
```

## Trailing slash

This is the most common mistake:

- `src/` — copy the **contents** of `src` into `dst`.
- `src` — copy the folder itself, giving `dst/src`.

```bash
rsync -a src dst/     # dst/src/a.txt
rsync -a src/ dst/    # dst/a.txt
```

## Mirror a folder: `--delete`

Deletes files from the destination that are not in the source:

```bash
rsync -av --delete <source>/ <destination>/;
```

**Preview first** with `-n` (dry run). It shows what would happen without changing anything:

```bash
rsync -avn --delete src/ dst/
# deleting extra.txt
```

## Show progress: `--progress`

```bash
rsync -a --progress <source> <destination>;
```

## Use a different SSH port: `-e`

```bash
rsync -avz -e "ssh -p <port>" <source> <user>@<hostname>:<path>;
```

## Troubleshooting

- `Permission denied` — check the permissions on both sides and your SSH key access.
- Connection timeout — check that the server is reachable and that a firewall is not blocking SSH.

**Remember:** use `-n` before `--delete`, and watch the trailing slash.

Reference: [rsync manual](https://man7.org/linux/man-pages/man1/rsync.1.html).
