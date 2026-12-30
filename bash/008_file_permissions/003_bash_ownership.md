# Bash `chown` Command - Change File Ownership

The `chown` command changes the owner and group of files and directories in a Unix-like operating system. Changing the owner **needs `sudo`**.

```bash
sudo chown <user>:<group> <file>;
```

## Forms

```bash
sudo chown <user> <file>          # owner only
sudo chown <user>:<group> <file>  # owner and group
sudo chown :<group> <file>        # group only
```

```bash
sudo chown -v nobody:nogroup run.sh
# changed ownership of 'run.sh' from root:root to nobody:nogroup
```

## Recursive: `-R`

Changes a directory and everything in it:

```bash
sudo chown -R <user>:<group> <directory>;
```

## Verbose: `-v`

Prints each change (as in the example above).

## Common uses

- Transfer ownership to another user.
- Set the group for shared files.
- Fix files that were created by `root` (e.g. after running something with `sudo`):

```bash
sudo chown -R $USER:$USER <directory>
```

**Remember:** check the result with `ls -l`.

Reference: [GNU Coreutils: chown](https://www.gnu.org/software/coreutils/manual/html_node/chown-invocation.html).
