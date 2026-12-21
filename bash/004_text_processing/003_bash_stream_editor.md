# Bash `sed` Command - Stream Editor

The `sed` command is a stream editor used to perform basic text transformations on an input stream, which could be a file or input from a pipeline.

## Example data

Create a file with three lines:

```bash
printf 'Hello World\nLine 1\nLine 2\n' > 003_example_test.txt
```

## Replace text: `s`

Replace the **first** occurrence of a pattern on each line:

```bash
sed 's/<old>/<new>/' <filename>;
```

```bash
sed 's/World/Bash/' 003_example_test.txt
# Hello Bash
# Line 1
# Line 2
```

Add `g` (global) to replace **every** occurrence on each line:

```bash
echo 'a a a' | sed 's/a/b/'
# b a a

echo 'a a a' | sed 's/a/b/g'
# b b b
```

## Edit a file in place: `-i`

The `-i` option allows you to edit files directly without needing to save separately. Try it on a copy first.

```bash
cp 003_example_test.txt 003_copy.txt
sed -i 's/World/Bash/g' 003_copy.txt
cat 003_copy.txt
# Hello Bash
# Line 1
# Line 2
```

On macOS, use `sed -i ''`.

## Print only changes: `-n`

The `-n` option suppresses automatic printing of the pattern space. With the `p` flag, only changed lines are printed:

```bash
sed -n 's/<old>/<new>/p' <filename>;
```

```bash
sed -n 's/Line/Row/p' 003_example_test.txt
# Row 1
# Row 2
```

## Extended regex: `-E`

The `-E` option allows extended regular expressions, which provide more powerful pattern matching. Parentheses create groups, and `\1`, `\2` refer back to them.

```bash
sed -E 's/(<expression>)/<new>/g' <filename>;
```

```bash
sed -E 's/(Line) ([0-9])/\2: \1/g' 003_example_test.txt
# Hello World
# 1: Line
# 2: Line
```

## Run a script file: `-f`

The `-f` option lets you load commands from a file:

```bash
sed -f <script> <filename>;
```

```bash
echo 's/World/Bash/g' > 003_script.sed
sed -f 003_script.sed 003_example_test.txt
# Hello Bash
# Line 1
# Line 2
```

## Show hidden characters: `-l` and `l`

The `l` command prints a line with non-printable characters made visible (`$` marks the end of the line). The `-l` option sets the line length at which `l` wraps its output.

```bash
sed -l <number> -n 'l' <filename>;
```

```bash
sed -l 8 -n 'l' 003_example_test.txt
# Hello W\
# orld$
# Line 1$
# Line 2$
```

## Select lines by number

```bash
sed -n '2p' 003_example_test.txt
# Line 1

sed '2d' 003_example_test.txt
# Hello World
# Line 2
```

- `2p` — print line 2 (use with `-n`).
- `2d` — delete line 2.

**Remember:** `sed` prints to the terminal and leaves the file unchanged unless you use `-i`.

Reference: [GNU sed manual](https://www.gnu.org/software/sed/manual/sed.html).
