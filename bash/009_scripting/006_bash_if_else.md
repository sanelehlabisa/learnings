# Bash If...Else

## Using If...Else Statements in Bash

This section explains how to use conditional statements in Bash scripting.

## If Statements

It allows execution of code based on a condition. The condition is enclosed in square brackets `[ ]` and the statement ends with `fi`, which marks the end of the if block.

Keep a space after `[` and before `]`, and put `;` before `then`.

- Example: If statement
```bash
# Basic if statement
num=15
if [ $num -gt 10 ]; then
    echo "Number is greater than 10"
fi
# Number is greater than 10
```

## If...Else Statement

- If...else statements provide a way to execute one block of code if a condition is true and another if it is false. The `else` keyword introduces the alternative block and the statement ends with `fi`.

- Example: If...Else Statement
```bash
# If..else statement
num=8
if [ $num -gt 10 ]; then
    echo "Number is greater than 10"
else
    echo "Number is 10 or less"
fi
# Number is 10 or less
```

## Elif Statement

- Allows you to check multiple conditions in sequence. The `elif` keyword stands for "else if" and the statement ends with `fi`.

- Example: Elif Statement
```bash
num=10
if [ $num -gt 10 ]; then
    echo "Number is greater than 10"
elif [ $num -eq 10 ]; then
    echo "Number is exactly 10"
else
    echo "Number is less than 10"
fi
# Number is exactly 10
```

## Nested If Statements

- Allows you to place an if inside another if statement, enabling more complex logic.

- Example: Nested If Statement
```bash
# Nested if statement
num=5
if [ $num -gt 0 ]; then
    if [ $num -lt 10 ]; then
        echo "Number is between 1 and 9"
    fi
fi
# Number is between 1 and 9
```

## Tip

Quote variables in the test, so an empty value does not cause an error:

```bash
if [ "$name" = "Alice" ]; then
    echo "Hi Alice"
fi
```

**Remember:** `[ $a -gt 3 ]` needs spaces. `[$a -gt 3]` fails with `command not found`.
