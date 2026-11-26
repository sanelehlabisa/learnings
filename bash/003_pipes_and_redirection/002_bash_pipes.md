# Bash Pipes

A pipe (`|`) sends one command's normal output into the next command's input.

## Example data

Create a file with one fruit per line:

```bash
printf '%s\n' apple banana apple cherry banana apple > 002_fruits.txt
```

## Connect two commands

`cat` reads the file; `head -n 2` keeps the first two lines.

```bash
cat 002_fruits.txt | head -n 2
# apple
# banana
```

## Remove duplicates

`uniq` removes **adjacent** duplicate lines, so sort first.

```bash
sort 002_fruits.txt | uniq
# apple
# banana
# cherry
```

## Chain commands

Count each fruit, then sort by count, highest first.

```bash
sort 002_fruits.txt | uniq -c | sort -rn
# 3 apple
# 2 banana
# 1 cherry
```

- `uniq -c` — count adjacent matching lines.
- `sort -rn` — sort numerically (`-n`) in reverse order (`-r`).

## Count matching lines

`grep` selects matching lines; `wc -l` counts them.

```bash
grep "apple" 002_fruits.txt | wc -l
# 3
```

## Display and save: `tee`

`tee` writes output to both the terminal and a file.

```bash
sort 002_fruits.txt | uniq | tee 002_unique.txt
```

Use `tee -a` to append instead of overwriting.

## Pipe vs. redirection

- `|` — send output to another command.
- `>` — send output to a file.
- A normal pipe carries **stdout**, not **stderr**.

References: [Bash pipelines](https://www.gnu.org/software/bash/manual/html_node/Pipelines.html) · [GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html).
