# Bash `tail` Command - Display Last Part of Files

The `tail` command is used to display the last part of files. By default it shows the last 10 lines.

## Example data

The examples below use `005_fruits.txt` from the `sort` notes (six lines, the last being `kiwis,3`).

## Last lines: `-n`

The `-n` option sets the number of last lines to display:

```bash
tail -n <num> <filename>;
```

```bash
tail -n 2 005_fruits.txt
# bananas,4
# kiwis,3
```

Use `-n +<num>` to start from line `<num>` and show everything after it:

```bash
tail -n +5 005_fruits.txt
# bananas,4
# kiwis,3
```

## Last bytes: `-c`

The `-c` option allows you to display the last number of bytes of a file instead of lines:

```bash
tail -c <num> <filename>;
```

```bash
tail -c 8 005_fruits.txt
# kiwis,3
```

The 8 bytes are `kiwis,3` plus the newline at the end of the file.

## Follow a file: `-f`

The `-f` option is used to follow a file as it grows. New lines appear as they are written, which is useful for log files. Press `Ctrl+C` to stop.

```bash
tail -f <filename>;
```

```bash
tail -f -n 1 005_fruits.txt
# kiwis,3
# (waits... then prints new lines as they are appended)
```

In another terminal, append a line to see it appear:

```bash
echo "new line" >> 005_fruits.txt
```

## Stop when a process ends: `--pid`

The `--pid` option terminates tailing after the process with the given PID dies. It is used with `-f`:

```bash
tail -f --pid=<num> <filename>;
```

```bash
sleep 5 &
tail -f --pid=$! 005_fruits.txt
# exits by itself after about 5 seconds
```

`$!` is the PID of the last background process.

**Remember:** `tail` shows the end of a file, and `head` shows the start. Use `-f` to watch a file live.

Reference: [GNU Coreutils: tail](https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html).
