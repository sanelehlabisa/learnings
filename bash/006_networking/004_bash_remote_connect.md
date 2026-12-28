# Bash `ssh` Command - OpenSSH SSH Client

The `ssh` command connects to a remote machine securely.

```bash
ssh <user>@<hostname>;
```

## Choose a port: `-p`

The default port is 22:

```bash
ssh -p <port> <user>@<hostname>;
```

## Use a key: `-i`

Authenticate with a private key file instead of a password:

```bash
ssh -i <private_key_path> <user>@<hostname>;
```

## Create and install a key

```bash
ssh-keygen -t ed25519
ssh-copy-id <user>@<hostname>
```

`ssh-keygen` creates a key pair in `~/.ssh/`. `ssh-copy-id` installs the public key (`.pub`) on the server, so you can log in without a password. Never share the private key.

## Run one command

Runs the command on the remote machine and returns without opening a shell:

```bash
ssh <user>@<hostname> 'df -h'
```

## Debug: `-v`

Prints details of the connection process. Add more `v`s (`-vvv`) for more detail:

```bash
ssh -v <user>@<hostname>;
```

## Set an option: `-o`

Overrides a config setting from the command line, for example to keep an idle connection alive:

```bash
ssh -o ServerAliveInterval=30 <user>@<hostname>;
```

## Common issues

- `Connection refused` — the SSH service is not running, or the port is wrong or blocked by a firewall.
- `Permission denied` — wrong username, password or key, or the server restricts access.
- `Host key verification failed` — the server's key changed. Verify the server, then remove the old entry with `ssh-keygen -R <hostname>`.
- Timeout — the host is unreachable. Check the network with `ping`.

**Remember:** `ssh` uses `-p` for the port, but `scp` uses `-P`.

Reference: [OpenSSH manual](https://man.openbsd.org/ssh).
