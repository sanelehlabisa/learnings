# Bash `ping` Command - Send Requests to Network Hosts

The `ping` command sends ICMP ECHO_REQUESTs to a network host. It is useful for checking network connectivity and diagnosing network issues.

On Linux, `ping` runs **until you press `Ctrl+C`**, so you usually limit it with `-c`.

```bash
ping <hostname>;
```

## Send a set number: `-c`

```bash
ping -c 2 localhost
# 64 bytes from localhost (127.0.0.1): icmp_seq=1 ttl=64 time=0.085 ms
# 64 bytes from localhost (127.0.0.1): icmp_seq=2 ttl=64 time=0.062 ms
#
# --- localhost ping statistics ---
# 2 packets transmitted, 2 received, 0% packet loss, time 1007ms
# rtt min/avg/max/mdev = 0.079/0.703/1.328/0.624 ms
```

Read the summary: `0% packet loss` means the host is reachable, and `time=` is the round-trip latency.

## Summary only: `-q`

```bash
ping -c 4 -q <hostname>
```

## Other options

- `-i <seconds>` — wait between packets (default is 1).
- `-s <bytes>` — packet size, useful for testing different sizes.
- `-t <num>` — set the IP Time to Live (TTL).

**Remember:** if `ping <name>` fails but `ping <ip-address>` works, the problem is DNS, not the network. On Windows, use `-n` instead of `-c`.

Reference: [ping manual](https://man7.org/linux/man-pages/man8/ping.8.html).
