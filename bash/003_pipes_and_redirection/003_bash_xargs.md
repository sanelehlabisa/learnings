# Bash xargs

`xargs` reads input and turns it into **arguments** for another command.

## Example data

Create a file with one name per line:

```bash
printf '%s\n' Liam Emma Noah > 003_names.txt
```

## Basic usage

Pass all three names to one `echo` command:

```bash
xargs echo "Hello" < 003_names.txt
# Hello Liam Emma Noah
```

By default, `xargs` splits input on whitespace. Large inputs may be split across several command runs.

## Limit items per run: `-n`

`-n N` uses at most N input arguments per command. Use `-n 1` for one at a time.

```bash
xargs -n 1 echo "Hello" < 003_names.txt
# Hello Liam
# Hello Emma
# Hello Noah
```

## Choose where each item goes: `-I`

`-I {}` replaces `{}` with each input line and runs the command once per line.

```bash
xargs -I {} touch "003_{}.txt" < 003_names.txt
# Creates: 003_Liam.txt, 003_Emma.txt, 003_Noah.txt
```

## Combine `find` and `xargs`

Find `.txt` files under the current directory and count their lines, including filenames with spaces.

```bash
find . -type f -name '*.txt' -print0 | xargs -0 -r wc -l
```

- `-type f` — find files only.
- `-print0` and `-0` — separate filenames with a null character, preserving spaces and newlines.
- `-r` — skip the command when input is empty (GNU `xargs`).

## Show commands as they run: `-t`

Prints each command before executing it:

```bash
xargs -t -n 1 echo "Hello" < 003_names.txt
```

**Remember:** a pipe passes input; `xargs` converts that input into command arguments.

Reference: [GNU Findutils: xargs](https://www.gnu.org/software/findutils/manual/html_node/find_html/Invoking-xargs.html).
