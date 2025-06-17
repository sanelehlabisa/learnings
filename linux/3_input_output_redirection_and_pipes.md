# Chapter 3: Input/Output Redirection and Pipes

Input/Output (I/O) redirection in Linux allows users to control where the input comes from and where the output goes. This chapter covers the various methods of redirecting input and output, as well as using pipes to connect commands.

## 3.1 Redirection

Redirection is the process of changing the standard input and output of commands. By default, commands read from standard input (STDIN) and write to standard output (STDOUT). Redirection allows you to change this behavior.

## 3.2 Redirecting Standard Output

To redirect the output of a command to a file, use the `>` operator. If the specified file does not exist, it will be created. If it does exist, its contents will be overwritten.

- **Command:** `command > file`
  - Example: `echo "Hello World" > output.txt` 
    - This command writes "Hello World" to `output.txt`.

To append data to an existing file instead of overwriting it, use the `>>` operator.

- **Command:** `command >> file`
  - Example: `echo "Another line" >> output.txt` 
    - This command adds "Another line" to the end of `output.txt`.

## 3.3 Appending Data to an Existing File

Using the `>>` operator allows you to append data without deleting existing content in the file. This is useful for logging or accumulating data over time.

- **Command:** `echo "New entry" >> log.txt`
  - This will add "New entry" to `log.txt` without removing previous entries.

## 3.4 Redirecting Standard Error

Standard error (STDERR) is used to output error messages. You can redirect the error messages to a file using the `2>` operator. 

- **Command:** `command 2> error.log`
  - Example: `ls non_existent_file 2> error.log` 
    - This command attempts to list a non-existent file and redirects the error message to `error.log`.

To redirect both standard output and standard error to the same file, use:

- **Command:** `command > output.log 2>&1`
  - Example: `ls non_existent_file > output.log 2>&1` 
    - This command sends both the output and error messages to `output.log`.

## 3.5 Redirecting Standard Input

You can also redirect input from a file to a command using the `<` operator. This allows you to feed the contents of a file as input to a command.

- **Command:** `command < file`
  - Example: `sort < unsorted_list.txt` 
    - This command sorts the contents of `unsorted_list.txt`.

## 3.6 Pipes

Pipes allow you to connect the output of one command directly to the input of another command using the `|` operator. This is useful for chaining commands together.

- **Command:** `command1 | command2`
  - Example: `ls -l | grep ".txt"` 
    - This command lists all files and then filters the results to show only `.txt` files.

Pipes can be used to combine multiple commands for more complex operations.

---

## Summary of Key Commands

- **Redirect Standard Output:** `command > file`
- **Append Output:** `command >> file`
- **Redirect Standard Error:** `command 2> error.log`
- **Redirect Both Output and Error:** `command > output.log 2>&1`
- **Redirect Standard Input:** `command < file`
- **Use Pipes:** `command1 | command2`