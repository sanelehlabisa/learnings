# Bash Script Arguments

## What are Arguments

Arguments are values you give to a script when you run it. They are written after the script name, and inside the script you read them using the special variables `$1` for the first argument, `$2` for the second and so on.

## Read Arguments

- Example: Using Two Arguments
```bash
#!/bin/bash
echo "Hello, $1!"
echo "Today is $2."
```
```bash
bash 010_greet.sh Liam Monday
# Hello, Liam!
# Today is Monday.
```
Wrap an argument in quotes if it contains spaces: `bash 010_greet.sh "Mary Ann" Monday`

Use braces from the tenth argument on: `${10}`. Without them, `$10` is read as `$1` followed by `0`.

## Special Variables

- `$0`: The name of the script
- `$1`, `$2`, ...: The first, second, ... argument
- `$#`: The number of arguments
- `$@`: All the arguments as separate words

- Example: Show the Special Variables
```bash
#!/bin/bash
echo "Script $0"
echo "Number of arguments $#"
echo "All arguments $@"
```
```bash
bash 010_info.sh red green blue
# Script 010_info.sh
# Number of arguments 3
# All arguments red green blue
```

## Loop Through All Arguments

Use `"$@"` in a for loop to handle every argument. Keep the quotes, so an argument with spaces stays in one piece.

```bash
#!/bin/bash
for item in "$@"; do
    echo "Item: $item"
done
```
```bash
bash 010_list.sh apple banana cherry
# Item: apple
# Item: banana
# Item: cherry
```

## Check the Number of Arguments

Use `$#` to make sure the user gave enough arguments, and show how to use the script. `exit 1` stops the script with a failure status.

- Example: Require an Argument
```bash
#!/bin/bash
if [ $# -lt 1 ]; then
    echo "Usage: $0 name"
    exit 1
fi
echo "Hello, $1!"
```
```bash
bash 010_hello.sh
# Usage: 010_hello.sh name
```

## Default Values

Use `${1:-default}` to use the default value when an argument is missing.
```bash
#!/bin/bash
name=${1:-World}
echo "Hello, $name!"
```
```bash
bash 010_welcome.sh
# Hello, World!
```

## Shift Arguments

The `shift` command removes the first argument, so `$2` becomes `$1` and so on.
```bash
#!/bin/bash
echo "First: $1"
shift
echo "Now first: $1"
echo "Left: $#"
```
```bash
bash 010_first.sh one two three
# First: one
# Now first: two
# Left: 2
```

**Remember:** always write `"$@"` with the quotes.
