# Bash Loops

## Using Loops in Bash

This section covers the use of loops in Bash scripting, including for, while and until loops.

## For Loops

Allows you to iterate over a list of items or a range of numbers. They are useful for repeating a task a specified number of times.

- Example: For Loop
```bash
for i in {1..5}; do
    echo "Iteration $i"
done
# Iteration 1
# ...
# Iteration 5
```

It also works on a list of words, or on files:

```bash
for f in *.txt; do
    echo "$f"
done
```

## While Loops

Executes a block of code as long as a specified condition is true. The condition is enclosed in square brackets `[ ]`, and the loop ends with `done`.

Update the variable inside the loop, or it never ends.

- Example: While Loop
```bash
count=1
while [ $count -le 5 ]; do
    echo "Count is $count"
    ((count++))
done
# Count is 1
# ...
# Count is 5
```

## Until Loops

`until` loops are similar to `while` loops, but they run until a specified condition becomes true.

- Example: Until loop
```bash
count=1
until [ $count -gt 5 ]; do
    echo "Count is $count"
    ((count++))
done
```

## Break and Continue

Break and continue statements are used to control loop execution. `break` exits the loop, while `continue` skips the rest of the current iteration and moves to the next one.

- Example: Break and Continue
```bash
for i in {1..5}; do
    if [ $i -eq 3 ]; then
        continue
    fi
    echo "Number $i"
    if [ $i -eq 4 ]; then
        break
    fi
done
# Number 1
# Number 2
# Number 4
```

## Nested Loops

Allows you to place one loop inside another, enabling more complex iteration patterns.

- Example: Nested Loops
```bash
for i in {1..3}; do
    for j in {1..2}; do
        echo "Outer loop $i, Inner loop $j"
    done
done
# Outer loop 1, Inner loop 1
# Outer loop 1, Inner loop 2
# Outer loop 2, Inner loop 1
# ...
```

## Read a file line by line

```bash
while read -r line; do
    echo "$line"
done < <filename>
```

**Remember:** `Ctrl+C` stops a loop that never ends.
