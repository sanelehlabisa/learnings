# Bash `chgrp` Command - Change Group Ownership

The `chgrp` command changes the group that owns a file or directory.

```bash
chgrp <group> <file>;
```

## Which groups can I use?

Without `sudo`, you can only change a file to a group **you belong to**. List yours with:

```bash
groups
# alice staff docker
```

Any other group fails:

```bash
chgrp root run.sh
# chgrp: changing group of 'run.sh': Operation not permitted
```

Use `sudo chgrp` to pick any group.

## Recursive: `-R`

```bash
chgrp -R <group> <directory>;
```

## Verbose: `-v`

Prints a message for every file processed:

```bash
chgrp -v <group> <file>;
```

**Remember:** `chown :<group> <file>` does the same job as `chgrp`.

Reference: [GNU Coreutils: chgrp](https://www.gnu.org/software/coreutils/manual/html_node/chgrp-invocation.html).
