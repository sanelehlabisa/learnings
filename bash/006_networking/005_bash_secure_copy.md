# Bash `scp` Command - Secure Copy

The `scp` command securely copies files between hosts on a network. It uses SSH, so the same login and keys work.

## Upload

Copy a local file to a remote machine:

```bash
scp <filename> <user>@<hostname>:<path>;
```

## Download

Put the remote location first and the local destination last (`.` is the current directory):

```bash
scp <user>@<hostname>:<path> .
```

## Copy a directory: `-r`

```bash
scp -r <directory> <user>@<hostname>:<path>;
```

## Choose a port: `-P`

The default port is 22. Note the **capital** `P`:

```bash
scp -P <port> <filename> <user>@<hostname>:<path>;
```

## Use a key: `-i`

```bash
scp -i <private_key> <filename> <user>@<hostname>:<path>;
```

## Other options

- `-v` — verbose output, for debugging.
- `-l <limit>` — limit bandwidth (in Kbit/s).

**Remember:** `scp` always overwrites existing files. For repeated or large copies, use `rsync`.

Reference: [OpenSSH scp manual](https://man.openbsd.org/scp).
