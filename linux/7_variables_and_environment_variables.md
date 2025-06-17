# Chapter 7: Variables and Environment Variables

In this chapter, we will explore the concept of variables in Linux, including how to define and use them, manage environment variables, and set the system path for easier command access.

## 7.1 Variables

Variables in Linux are used to store data that can be referenced and manipulated in scripts or the command line. They can hold strings, numbers, or other data types.

### Defining Variables
- **Syntax:** `variable_name=value`
  - Example: `my_var="Hello, World!"`
  
### Accessing Variables
- To access the value of a variable, prefix it with a dollar sign (`$`).
  - Example: `echo $my_var`
    - This command outputs: `Hello, World!`

### Variable Naming Conventions
- Variable names must start with a letter or underscore.
- They can contain letters, numbers, and underscores but cannot have spaces or special characters.

## 7.2 Environment Variables

Environment variables are a type of variable that affect the behavior of processes on the system. They are typically set at the system level and can be accessed by any process running in that environment.

### Common Environment Variables
- **`HOME`:** The home directory of the current user.
- **`PATH`:** A colon-separated list of directories that the shell searches for executable files.
- **`USER`:** The username of the current user.
- **`SHELL`:** The path to the current user's shell.

### Viewing Environment Variables
- **Command:** `printenv`
  - Displays all environment variables and their values.
  
- **Command:** `echo $VARIABLE_NAME`
  - Example: `echo $HOME`
    - Displays the home directory of the current user.

## 7.3 Setting Variables

You can set both regular and environment variables in the shell.

### Setting Regular Variables
- **Command:** `variable_name=value`
  - Example: `my_var="Test"`

### Setting Environment Variables
To set an environment variable that is available to child processes, use the `export` command.

- **Command:** `export VARIABLE_NAME=value`
  - Example: `export MY_VAR="Environment Variable"`
  
After exporting, you can access `MY_VAR` in any child process.

## 7.4 Setting the PATH

The `PATH` environment variable specifies the directories the shell searches for executable files. Modifying the `PATH` allows you to run executables from custom directories without specifying their full paths.

### Viewing the Current PATH
- **Command:** `echo $PATH`
  - Displays the current directories in the `PATH`.

### Adding a Directory to the PATH
To add a new directory to the `PATH`, use the following syntax:

- **Command:** `export PATH=$PATH:/new/directory/path`
  - Example: `export PATH=$PATH:/usr/local/bin`
  
This command appends `/usr/local/bin` to the existing `PATH`.

### Making PATH Changes Permanent
To make changes to the `PATH` permanent, add the export command to your shell configuration file (e.g., `.bashrc` or `.bash_profile`).

- **Command:** `echo 'export PATH=$PATH:/new/directory/path' >> ~/.bashrc`
  - Run `source ~/.bashrc` to apply the changes immediately.

---

## Summary of Key Commands

- **Define Variable:** `variable_name=value`
- **Access Variable:** `echo $variable_name`
- **View Environment Variables:** `printenv` or `echo $VARIABLE_NAME`
- **Set Environment Variable:** `export VARIABLE_NAME=value`
- **View Current PATH:** `echo $PATH`
- **Add to PATH:** `export PATH=$PATH:/new/directory/path`
- **Make PATH Permanent:** Add `export PATH=...` to `~/.bashrc` or `~/.bash_profile`