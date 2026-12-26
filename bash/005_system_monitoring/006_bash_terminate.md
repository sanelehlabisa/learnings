# Bash `kill` Command - Terminate Processes

The `kill` command sends a **signal** to a process. By default the signal asks the process to terminate, which stops programs that are stuck or using too many resources.

```bash
kill <pid>;
```

Find the PID first with `ps` or `pgrep`:

```bash
pgrep sleep
# 4321
kill 4321
```

## Signals: `-l`

The `-l` option lists the available signal names:

```bash
kill -l
#  1) SIGHUP	 2) SIGINT	 3) SIGQUIT	 4) SIGILL	 5) SIGTRAP
#  ...
```

The two that matter:

- `SIGTERM` (15) — the default. Asks the process to stop and lets it clean up.
- `SIGKILL` (9) — stops the process immediately. It cannot be caught or ignored.

## Force kill: `-9`

Use it only when a normal `kill` does not work:

```bash
kill -9 <pid>;
```

## Choose a signal: `-s`

```bash
kill -s SIGTERM <pid>;
```

## Kill by name

```bash
pkill <name>
```

**Remember:** try `kill <pid>` first and `kill -9` last. A killed process leaves exit code `143` (TERM) or `137` (KILL), which you can see in `$?`.

Reference: [kill manual](https://man7.org/linux/man-pages/man1/kill.1.html).
