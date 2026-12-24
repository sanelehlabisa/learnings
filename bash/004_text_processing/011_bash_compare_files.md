# Bash `diff` Command - Compare Files

The `diff` command compares two files line by line and shows which lines are different.

## Example data

```bash
printf 'red\ngreen\nblue\n' > 011_color1.txt;
printf 'red\nyellow\nblue\n' > 011_color2.txt;
printf 'Hello\n' > 011_a.txt;
printf 'HELLO\n' > 011_b.txt;
```

## Basic usage

```bash
diff <filename-1> <filename-2>;
```

```bash
diff 011_color1.txt 011_color2.txt
# 2c2
# < green
# ---
# > yellow
```

`2c2` means line 2 of the first file was **c**hanged into line 2 of the second. `<` is the first file, `>` is the second.

## Unified format: `-u`

Shows changes with surrounding lines. Removed lines start with `-` and added lines start with `+`. This is the format used by `git diff`.

```bash
diff -u 011_color1.txt 011_color2.txt
# --- 011_color1.txt   (timestamp)
# +++ 011_color2.txt   (timestamp)
# @@ -1,3 +1,3 @@
#  red
# -green
# +yellow
#  blue
```

## Only say if they differ: `-q`

```bash
diff -q 011_color1.txt 011_color2.txt
# Files 011_color1.txt and 011_color2.txt differ
```

## Ignore case and spaces: `-i` and `-w`

```bash
diff -i 011_a.txt 011_b.txt
# (no output: the files match ignoring case)
```

`-w` ignores all whitespace differences.

## Exit code

`diff` exits with `0` if the files are the same and `1` if they differ, so it works in an `if`:

```bash
if diff -q 011_color1.txt 011_color2.txt > /dev/null; then
    echo "Same"
else
    echo "Different"
fi
# Different
```

**Remember:** no output from `diff` means the files are identical.

Reference: [GNU Diffutils manual](https://www.gnu.org/software/diffutils/manual/diffutils.html).
