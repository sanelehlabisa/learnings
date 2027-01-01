# Bash `case` Statement

## The `case` Statement

The `case` statement checks one value against several patterns and runs the code for the first pattern that matches. It is a cleaner way to write a long chain of `if...elif...else`.

## Syntax

Each pattern ends with `)` and each block ends with `;;`. The statement ends with `esac`.
```bash
case value in
    pattern1)
        commands
        ;;
    pattern2)
        commands
        ;;
esac
```

Create each example script with a heredoc, make it executable, then pass a value as an argument:

- Example: Case Checking a Fruit
```bash
cat > 007_fruits.sh << 'EOF'
#!/bin/bash
fruit=$1
case $fruit in
    apple)
        echo "Apples are red or green"
        ;;
    banana)
        echo "Bananas are yellow"
        ;;
    *)
        echo "I don't know that fruit"
        ;;
esac
EOF
chmod +x 007_fruits.sh
./007_fruits.sh apple
# Apples are red or green
```
The script gets the fruit from its first argument (`$1`). The `*)` pattern matches anything, so it works like `else`. It runs when no other pattern matched.

- Example: Weekday or Weekend
```bash
#!/bin/bash
case $1 in
    Mon|Tue|Wed|Thu|Fri)
        echo "Weekday"
        ;;
    Sat|Sun)
        echo "Weekend"
        ;;
    *)
        echo "Not a day"
        ;;
esac
```
Use `|` to match more than one pattern.

- Example: Check a File Type
```bash
cat > 007_filetype.sh << 'EOF'
#!/bin/bash
case $1 in
    *.jpg|*.png)
        echo "Image file"
        ;;
    *.txt)
        echo "Text file"
        ;;
    *)
        echo "Other file"
        ;;
esac
EOF
chmod +x 007_filetype.sh
./007_filetype.sh photo.png
# Image file
```
`*` matches any text, so `*.txt` matches any name ending in `.txt`.

- Example: Yes or No
```bash
cat > 007_answer.sh << 'EOF'
#!/bin/bash
case $1 in
    [Yy]|[Yy]es)
        echo "You said yes"
        ;;
    [Nn]|[Nn]o)
        echo "You said no"
        ;;
esac
EOF
chmod +x 007_answer.sh
./007_answer.sh Yes
# You said yes
```
`[Yy]` matches either `Y` or `y`. With no `*)`, anything else (like `YES`) prints nothing.

- Example: A menu
```bash
cat > 007_manu.sh << 'EOF'
#!/bin/bash
case $1 in
    1) echo "Starting..." ;;
    2) echo "Stopping..." ;;
    3) echo "Restarting..." ;;
    *) echo "Choose 1, 2, or 3" ;;
esac
EOF
chmod +x 007_manu.sh
./007_manu.sh 2
# Stopping...
```
Short blocks can be written on one line, with `;;` at the end.

**Remember:** put `*)` last, since the first matching pattern wins.
