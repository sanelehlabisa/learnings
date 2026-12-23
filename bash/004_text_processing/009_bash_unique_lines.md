# Bash `uniq` Command - Remove Duplicate Lines

The `uniq` command removes repeated lines, so each line shows only once. By default it only removes duplicates that are **next to each other**, so `sort` first.

## Example data

```bash
printf '%s\n' apple banana apple cherry banana apple > 009_fruits.txt;
```

## Basic usage

```bash
sort 009_fruits.txt | uniq
# apple
# banana
# cherry
```

Without `sort`, nothing is removed here because no duplicates are adjacent.

## Count: `-c`

Shows how many times each line appears:

```bash
sort 009_fruits.txt | uniq -c
#       3 apple
#       2 banana
#       1 cherry
```

## Only duplicates: `-d`

```bash
sort 009_fruits.txt | uniq -d
# apple
# banana
```

## Only unique lines: `-u`

Lines that appear exactly once:

```bash
sort 009_fruits.txt | uniq -u
# cherry
```

## Ignore case: `-i`

```bash
printf 'Apple\napple\n' | uniq -i
# Apple
```

**Remember:** `sort | uniq -c | sort -rn` gives a count of each line, highest first.

Reference: [GNU Coreutils: uniq](https://www.gnu.org/software/coreutils/manual/html_node/uniq-invocation.html).
