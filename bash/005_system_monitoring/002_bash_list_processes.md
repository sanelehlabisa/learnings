# Bash `top` Command - Display Linux Tasks

The `top` command displays Linux tasks and is useful for monitoring system performance in real time. Press `q` to quit.

```bash
top
```

## Understanding the output

The header shows uptime, load average, tasks, CPU and memory. Each row is a process:

- `PID` — process ID.
- `USER` — the user that owns the process.
- `%CPU` and `%MEM` — CPU and memory usage.
- `RES` — physical memory the process is using.
- `S` — status (`S` sleeping, `R` running).
- `TIME+` — total CPU time used so far.
- `COMMAND` — the command that started the process.

## One user: `-u`

```bash
top -u <user>
```

## Run once and exit: `-b` and `-n`

`-b` is batch mode (plain text, good for files and pipes) and `-n` sets the number of updates before `top` exits:

```bash
top -b -n 1 | head -12
# top - 08:28:29 up  7:06,  2 users,  load average: 0.95, 0.52, 0.33
# Tasks:  45 total,   1 running,  44 sleeping,   0 stopped,   0 zombie
# %Cpu(s):  1.1 us,  1.1 sy,  0.0 ni, 97.8 id, ...
# MiB Mem :   3738.2 total,   2390.1 free, ...
```

## Useful options

- `-d <seconds>` — time between updates (default is 3).
- `-p <pid>` — watch one specific process.

## Useful keys inside `top`

- `P` — sort by CPU.
- `M` — sort by memory.
- `k` — kill a process (asks for the PID).

**Remember:** `ps` is a snapshot, `top` is live.

Reference: [top manual](https://man7.org/linux/man-pages/man1/top.1.html).
