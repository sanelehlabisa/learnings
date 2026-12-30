# Bash `chmod` Command - Change File Permissions

The `chmod` command changes the permissions of a file in a Unix-like operating system. It sets who can read, write or execute it.

```bash
chmod <mode> <file>;
```

## Numeric mode

Sets all permissions at once (see the numbers in the permissions note):

```bash
chmod 644 run.sh
# -rw-r--r--

chmod 755 run.sh
# -rwxr-xr-x
```

## Symbolic mode

Changes only what you name: **who** (`u` owner, `g` group, `o` others, `a` all), then `+` add, `-` remove or `=` set, then `r`, `w`, `x`.

```bash
chmod u+x run.sh      # owner can execute
chmod go-rwx run.sh   # group and others lose everything
chmod a-x run.sh      # nobody can execute
chmod +x run.sh       # make it executable
```

The most common use is making a script runnable:

```bash
chmod +x run.sh
./run.sh
# hi
```

Without it: `Permission denied`.

## Recursive: `-R`

Applies the mode to a directory and everything in it:

```bash
chmod -R <mode> <directory>;
```

Be careful with numbers here. `chmod -R 700 dir` also makes every file executable. To change files and directories differently, use symbolic mode (e.g. `chmod -R go-w dir`).

## Verbose: `-v`

Shows each change:

```bash
chmod -v 600 run.sh
# mode of 'run.sh' changed from 0640 (rw-r-----) to 0600 (rw-------)
```

**Remember:** `chmod` needs ownership of the file (or `sudo`).

Reference: [GNU Coreutils: chmod](https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html).
