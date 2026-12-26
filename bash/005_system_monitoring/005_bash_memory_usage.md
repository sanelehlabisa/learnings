# Bash `free` Command - Display Free and Used Memory

The `free` command displays the amount of free and used memory in the system. It is useful for monitoring memory usage.

## Human-readable: `-h`

By default `free` shows kilobytes. Use `-h` for `Mi` and `Gi`:

```bash
free -h
#                total        used        free      shared  buff/cache   available
# Mem:           3.7Gi       737Mi       2.0Gi       4.5Mi       1.0Gi       2.9Gi
# Swap:          1.0Gi        56Mi       967Mi
```

- `Mem` — physical RAM. `Swap` — disk space used as extra memory.
- `buff/cache` — memory used to cache files. Linux frees it when programs need it.
- `available` — memory that programs can actually use. **This is the number to watch**, not `free`.

## Keep watching: `-s`

Refresh every N seconds (press `Ctrl+C` to stop):

```bash
free -h -s 5
```

## Add a total: `-t`

Adds a line combining RAM and swap:

```bash
free -ht
# Total:         4.7Gi       791Mi       2.9Gi
```

**Remember:** low `free` is normal on Linux. Low `available` is the problem.

Reference: [free manual](https://man7.org/linux/man-pages/man1/free.1.html).
