# Bash `tr` Command - Translate or Delete Characters

The `tr` (translate) command replaces characters with other characters. It can also delete characters, or squeeze repeated ones into one.

`tr` reads from **stdin only**, so use a pipe or `<` (it does not take a filename).

```bash
echo "<text>" | tr <original> <replace>;
tr <original> <replace> < <filename>;
```

## Upper and lower case

```bash
echo "Hello World" | tr "a-z" "A-Z"
# HELLO WORLD

echo "Hello World" | tr "[:upper:]" "[:lower:]"
# hello world
```

## Delete characters: `-d`

```bash
echo "Order 123 is ready" | tr -d "0-9"
# Order  is ready
```

## Squeeze repeats: `-s`

```bash
echo "too   many    spaces" | tr -s " "
# too many spaces
```

## One word per line

```bash
echo "red green blue" | tr " " "\n"
# red
# green
# blue
```

**Remember:** `tr` works on single characters, not words. Use `sed` to replace words.

Reference: [GNU Coreutils: tr](https://www.gnu.org/software/coreutils/manual/html_node/tr-invocation.html).
