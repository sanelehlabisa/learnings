# Chapter 9: Automation of Commands Using Shell Scripts

Shell scripts are powerful tools for automating tasks in UNIX-like systems. This chapter introduces the basics of writing shell scripts, using variables, implementing loops, and conditional statements.

## 9.1 Basic Shell Script

A shell script is a text file containing a sequence of commands that the shell can execute. To create a shell script, follow these steps:

### Creating a Shell Script
1. Open a text editor (e.g., `nano`, `vim`, or `gedit`).
2. Start with the shebang line to specify the interpreter.
   - **Example:** `#!/bin/bash`
3. Write your commands below the shebang line.

### Example
```bash
#!/bin/bash
echo "Hello, World!"
```
Making the Script Executable

Command: `chmod +x script.sh`
This command makes the script executable.

Running the Script
Command: `./script.sh`

## 9.2 Using Variables
Variables in shell scripts can store data and be used throughout the script. To define a variable, use the following syntax:

Defining Variables
Syntax: `variable_name=value`
Example: `greeting="Hello, World!"`
Accessing Variables
To access the value of a variable, prefix it with a dollar sign (`$`).
Example: `echo $greeting`
Example Script with Variables
```bash
#!/bin/bash
name="Alice"
echo "Hello, $name!"
```

## 9.3 Looping with ‘for’
The for loop allows you to execute a block of code multiple times. It iterates over a list of items.

```bash
for variable in list
do
    commands
done
```
Example
```bash
#!/bin/bash
for i in {1..5}
do
    echo "Number $i"
done
```
This script will output:

```bash
Number 1
Number 2
Number 3
Number 4
Number 5
```

## 9.4 Conditional Statements
Conditional statements allow you to execute commands based on certain conditions. The most common conditional statement in shell scripts is the if statement.

```bash
if [ condition ]; then
    commands
elif [ condition ]; then
    commands
else
    commands
fi
```
Example
```bash
#!/bin/bash
number=10

if [ $number -gt 5 ]; then
    echo "$number is greater than 5"
elif [ $number -eq 5 ]; then
    echo "$number is equal to 5"
else
    echo "$number is less than 5"
fi
```
This script checks the value of number and prints the appropriate message.

Summary of Key Commands
Create a Shell Script: Use a text editor and start with `#!/bin/bash`.
Make Executable: `chmod +x script.sh`
Run Script: `./script.sh`
Define Variable: `variable_name=value`
Access Variable: `echo $variable_name`
For Loop Syntax:
```bash
for variable in list
do
    commands
done
```
If Statement Syntax:
```bash
if [ condition ]; then
    commands
elif [ condition ]; then
    commands
else
    commands
fi
```