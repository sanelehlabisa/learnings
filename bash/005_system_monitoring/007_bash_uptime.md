# Bash `uptime` Command - System Runtime

The `uptime` command shows how long the system has been running.

```bash
uptime
#  08:52:49 up 11:12,  2 users,  load average: 0.09, 0.18, 0.33
```

From left to right: current time, time since boot, logged-in users, and the **load average**.

## Load average

The three numbers are the average load over the last 1, 5 and 15 minutes. As a rule of thumb, a load below your number of CPU cores is healthy. Check the cores with `nproc`.

## Readable and boot time: `-p` and `-s`

```bash
uptime -p
# up 11 hours, 12 minutes

uptime -s
# 2026-12-25 21:40:12   (the time the system booted)
```

**Remember:** the same load average appears in the first line of `top`.

Reference: [uptime manual](https://man7.org/linux/man-pages/man1/uptime.1.html).
