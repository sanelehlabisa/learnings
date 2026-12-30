# Bash File Permissions and Ownership

In Unix-like operating systems, file permissions and ownership are crucial for managing access to files and directories.

Each file has an **owner**, a **group** and a set of **permissions** that determine who can read, write or execute it.

## Reading permissions: `ls -l`

```bash
ls -l run.sh
# -rwxr-xr-- 1 alice staff 8 Dec 30 21:13 run.sh
```

The first column is the permissions. After the first character (`-` file, `d` directory), there are three groups of three, for the **owner**, the **group** and **others**:

```
-  rwx  r-x  r--
   owner group others
```

- `r` — read.
- `w` — write.
- `x` — execute (for a directory: enter it).
- `-` — not allowed.

So `rwxr-xr--` means the owner can read, write and execute, the group can read and execute, and others can only read.

## Numeric permissions

Each permission has a value, and you add them up: `r`=4, `w`=2, `x`=1.

| Number | Permissions |
|--------|-------------|
| 7 | `rwx` (4+2+1) |
| 6 | `rw-` (4+2) |
| 5 | `r-x` (4+1) |
| 4 | `r--` |
| 0 | `---` |

The three digits are owner, group and others. `755` means `rwxr-xr-x`, and `644` means `rw-r--r--`.

## Common values

- `644` — normal file (owner edits, everyone reads).
- `755` — script or directory (everyone can run or enter it).
- `600` — private file (only the owner), e.g. SSH private keys.

## Commands

- `chmod` — change permissions.
- `chown` — change the owner.
- `chgrp` — change the group.

**Remember:** a script needs `x` before you can run it with `./script.sh`.
