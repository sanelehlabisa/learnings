# Bash `read` Command - Read User Input

## Using the `read` Command

The `read` command waits for the user to type a line and press Enter, and stores what was typed in a variable.

## Basic Usage

- Example: Ask for a Name
```bash
#!/bin/bash
echo "What is your name?"
read name
echo "Hello, $name!"
```
```bash
bash 011_name.sh
# What is your name?
# Liam
# Hello, Liam!
```

## Show a Prompt (`-p`)

Use `-p` to show a prompt on the same line as the input.

- Example: Prompt on the Same Line
```bash
#!/bin/bash
read -p "Enter your age: " age
echo "You are $age years old."
```
```bash
bash 011_age.sh
# Enter your age: 30
# You are 30 years old.
```

## Read Several Values

Give `read` several variable names. It splits on spaces, one word per variable, and the last variable gets the rest of the line.

- Example: First and Last Name
```bash
#!/bin/bash
read -p "First and last name: " first last
echo "First: $first"
echo "Last: $last"
```
```bash
bash 011_fullname.sh
# First and last name: Ada Byron Lovelace
# First: Ada
# Last: Byron Lovelace
```

## Hide the Input (`-s`)

Use `-s` to hide what the user types, for example for passwords.

- Example: Hidden Input
```bash
#!/bin/bash
read -s -p "Password: " pass
echo
echo "Your password has ${#pass} characters."
```
```bash
bash 011_secret.sh
# Password:
# Your password has 9 characters.
```

## Read a File Line by Line

Use `read` in a `while` loop to go through a file one line at a time. The `-r` option keeps backslashes as they are, and `IFS=` keeps spaces at the start of lines.

- Example: Read names.txt
```bash
printf "Liam\nEmma\nNoah\n" > 011_names.txt
```
```bash
#!/bin/bash
while IFS= read -r line; do
    echo "Name: $line"
done < 011_names.txt
```
```bash
bash 011_lines.sh
# Name: Liam
# Name: Emma
# Name: Noah
```

Keep the final `\n` in the `printf`. If the last line has no newline, the loop skips it. To handle that, add `|| [ -n "$line" ]`:

```bash
while IFS= read -r line || [ -n "$line" ]; do
```

## Read from a Variable

Use `<<<` to feed a string to `read`, for example to split it:

```bash
read a b <<< "one two three"
echo "$a | $b"
# one | two three
```

## Option Overview

```
-p "text": Show a prompt
-s: Do not show what is typed
-r: Keep backslashes as normal characters
-t 5: Stop waiting after 5 seconds
-n 1: Stop after 1 character, without waiting for Enter
```

**Remember:** use `-r` by default, so `\t` is not turned into `t`.
