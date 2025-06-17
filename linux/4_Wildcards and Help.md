# Chapter 4: Wildcards, Filename Conventions, and Getting Help

In this chapter, we will explore the use of wildcards for file manipulation, discuss proper filename conventions, and learn how to access help through online manuals in Linux.

## 4.1 Wildcards

Wildcards are special characters that allow you to match filenames or directory names based on specific patterns. They are useful for performing operations on multiple files at once.

- **`*` (Asterisk):** Matches any number of characters, including none.
  - Example: `ls *.txt`
    - This command lists all files in the current directory that end with `.txt`.

- **`?` (Question Mark):** Matches exactly one character.
  - Example: `ls file?.txt`
    - This command matches files like `file1.txt`, `fileA.txt`, but not `file10.txt`.

- **`[]` (Square Brackets):** Matches any one of the enclosed characters.
  - Example: `ls file[1-3].txt`
    - This command matches `file1.txt`, `file2.txt`, and `file3.txt`.

- **`{}` (Curly Braces):** Matches a specific set of patterns.
  - Example: `mkdir newdir{1,2,3}`
    - This command creates directories `newdir1`, `newdir2`, and `newdir3`.

## 4.2 Filename Conventions

When naming files and directories in Linux, it's essential to follow certain conventions to avoid issues and maintain clarity.

- Use only alphanumeric characters (letters and numbers), underscores (_), and dots (.) in filenames.
- Avoid special characters such as `/`, `*`, `&`, `%`, and spaces.
- Filenames should ideally start with a lowercase letter.
- Use descriptive names that indicate the content or purpose of the file.
- For code files, use appropriate extensions (e.g., `.c` for C code, `.sh` for shell scripts).

## 4.3 Getting Help (On-line Manuals)

Linux provides built-in manuals for commands and programs, accessible through the `man` command. These manuals contain detailed information about command usage, options, and examples.

- **Command:** `man <command>`
  - Example: `man ls`
    - Displays the manual page for the `ls` command.

- **Brief Description:** Use `whatis <command>` to get a short description of a command.
  - Example: `whatis grep`
    - Provides a one-line description of the `grep` command.

- **Search for Commands:** If you are unsure of the command name, use:
  - **Command:** `man -k <keyword>`
    - Example: `man -k list`
      - Lists all commands related to the keyword "list".

- **Get Help with Options:** To see available options for a specific command:
  - **Command:** `command --help`
    - Example: `ls --help`
      - Displays help information for the `ls` command.

---

## Summary of Key Commands

- **Wildcard Usage:**
  - `*` - Matches any number of characters.
  - `?` - Matches exactly one character.
  - `[]` - Matches any one of the enclosed characters.
  - `{}` - Matches a specific set of patterns.

- **Filename Conventions:** Use alphanumeric characters, avoid special characters, and use descriptive names.

- **Getting Help:**
  - `man <command>` - Access the manual for a command.
  - `whatis <command>` - Get a brief description of a command.
  - `man -k <keyword>` - Search for commands related to a keyword.
  - `command --help` - Get help with command options.
