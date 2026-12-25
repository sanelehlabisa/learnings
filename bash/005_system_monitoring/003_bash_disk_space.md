# Bash `df` Command - File System Disk Space Usage

The `df` command reports file system disk space usage. It is useful for checking available storage on a machine.

## Human-readable: `-h`

By default `df` shows sizes in 1K blocks, which is hard to read. Use `-h` for `K`, `M` and `G`:

```bash
df -h
# Filesystem      Size  Used Avail Use% Mounted on
# /dev/sdf       1007G  5.2G  951G   1% /
```

- `Filesystem` — the name of the file system.
- `Size`, `Used`, `Avail` — total, used and free space.
- `Use%` — percentage used.
- `Mounted on` — the directory where the file system is mounted.

## One location

Give a path to see only the file system that holds it:

```bash
df -h /
df -h .
```

## File system type: `-T`

```bash
df -hT
# Filesystem     Type  Size  Used Avail Use% Mounted on
# /dev/sdf       ext4 1007G  5.2G  951G   1% /
```

## Inodes: `-i`

Shows inode usage instead of space. A disk can be "full" because it ran out of inodes (file entries), even with free space.

```bash
df -i
```

**Remember:** `df` shows space per file system. To see how big a folder is, use `du -sh <directory>`.

Reference: [GNU Coreutils: df](https://www.gnu.org/software/coreutils/manual/html_node/df-invocation.html).
