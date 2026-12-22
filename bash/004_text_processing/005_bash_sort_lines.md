# Bash `sort` Command - Sort Lines on Text Files

The `sort` command is used to sort lines of text files. By default it sorts alphabetically and leaves the original file unchanged.

## Example data

Create a file with one `name,count` pair per line:

```bash
echo "bananas,2
apples,1
kiwis,3
oranges,20
bananas,4
kiwis,3" > 005_fruits.txt;
```

## Basic usage

To sort a file, use:

```bash
sort <filename>;
```

```bash
sort 005_fruits.txt
# apples,1
# bananas,2
# bananas,4
# kiwis,3
# kiwis,3
# oranges,20
```

## Reverse order: `-r`

The `-r` option allows you to sort in reverse:

```bash
sort -r <filename>;
```

```bash
sort -r 005_fruits.txt
# oranges,20
# kiwis,3
# kiwis,3
# bananas,4
# bananas,2
# apples,1
```

## Sort by a field: `-t` and `-k`

The `-t` option specifies the delimiter that separates fields. The `-k` option picks which field to sort on, as `-k<start>,<end>`.

```bash
sort -t "<separator>" -k<num>,<num> <filename>;
```

```bash
sort -t "," -k2,2 005_fruits.txt
# apples,1
# bananas,2
# oranges,20
# kiwis,3
# kiwis,3
# bananas,4
```

`oranges,20` comes before `kiwis,3` because the default sort is alphabetical: `"20"` sorts before `"3"`.

## Sort numerically: `-n`

Add `n` to the key to compare values as numbers:

```bash
sort -t "," -k2,2n 005_fruits.txt
# apples,1
# bananas,2
# kiwis,3
# kiwis,3
# bananas,4
# oranges,20
```

Combine with `r` for highest first: `-k2,2nr`.

## Remove duplicates: `-u`

The `-u` option keeps only the first of any identical lines:

```bash
sort -u 005_fruits.txt
# apples,1
# bananas,2
# bananas,4
# kiwis,3
# oranges,20
```

**Remember:** use `-n` for numbers, otherwise `20` sorts before `3`.

Reference: [GNU Coreutils: sort](https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html).
