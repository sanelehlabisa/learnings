# Bash Operators

## Understanding Bash Operators

This section gives an overview of operators used in Bash scripting, including comparison, string, arithmetic, logical and file test operators.

## Comparison Operators

For **numbers**:

- `-eq` Equal to
- `-ne` Not equal to
- `-lt` Less than
- `-le` Less than or equal to
- `-gt` Greater than
- `-ge` Greater than or equal to

```bash
a=5; b=10
[ $a -lt $b ] && echo "a is less than b"
# a is less than b
```

## String Comparison Operators

- `=` Equal to
- `!=` Not equal to
- `<` Less than, in ASCII alphabetical order
- `>` Greater than, in ASCII alphabetical order

Inside `[ ]`, escape `<` and `>` (`\<`), or use `[[ ]]`. Otherwise they are treated as redirection.

```bash
[ "abc" = "abc" ] && echo "same"
[[ "apple" < "banana" ]] && echo "apple comes first"
```

## Arithmetic Operators

- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division
- `%` Modulus (remainder of division)
- `**` Exponentiation

Arithmetic goes inside `$(( ))`

```bash
echo $((7 % 3))
# 1
```

## Logical Operators

- `&&` AND
- `||` OR
- `!` NOT

```bash
[ $a -gt 0 ] && [ $a -lt 10 ] && echo "between 1 and 9"
[ ! -e missing.txt ] && echo "file does not exist"
```

## File Test Operators

- `-e` check if a file exists
- `-d` check if a directory exists
- `-f` check if a file is a regular file
- `-s` check if a file is not empty

```bash
[ -f notes.txt ] && echo "notes.txt is a file"
```

**Remember:** use `-eq`, `-lt`, etc. for numbers and `=`, `!=` for strings.
