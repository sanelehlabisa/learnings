# Bash `ps` Command - Snapshot of Current Processes

The `ps` command reports a snapshot of current processes. It is useful for monitoring and managing processes on a machine.

## Basic usage

With no options, `ps` shows only the processes in your current terminal:

```bash
ps
#     PID TTY          TIME CMD
#    9371 pts/6    00:00:00 bash
#    9373 pts/6    00:00:00 ps
```

## All processes: `-e`, `-f` and `aux`

- `-e` — show **all** processes. A `?` in the TTY column means the process has no terminal.
- `-f` — show more detail (user, parent PID, full command).

```bash
ps -ef
# UID          PID    PPID  C STIME TTY          TIME CMD
# root           1       0  0 01:23 ?        00:01:00 /sbin/init
```

`ps aux` is the other common form and also shows `%CPU` and `%MEM`:

```bash
ps aux
# USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
# root           1  0.2  0.2  22000  8556 ?        Ss   01:23   1:00 /sbin/init
```

## One user: `-u`

```bash
ps -u <user>;
```

## Find a process

Pipe into `grep` to find a process by name:

```bash
ps aux | grep '<name>'
```

The `grep` command itself shows up in the results. Use `pgrep <name>` for a clean list of PIDs.

**Remember:** `ps` is a snapshot. Use `top` to watch processes live.

Reference: [ps manual](https://man7.org/linux/man-pages/man1/ps.1.html).
