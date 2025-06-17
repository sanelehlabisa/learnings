# Introduction to Linux Commands

Linux is a powerful operating system widely used for various applications, especially in server environments. This document outlines basic commands and operations in Linux, focusing on navigation, file management, and other essential functionalities.

## Chapter 1: Introduction to Linux

### 1.1 Overview of Linux
- Linux is an open-source operating system based on Unix.
- It offers a command-line interface (CLI) for users to interact with the system.

### 1.2 Logging In
- Upon logging in, you are placed in your home directory, which is named after your username.

### 1.3 Listing Files and Directories
- **Command:** `ls`
  - Lists the contents of the current directory.
  - Hidden files (those starting with a dot) are not shown by default.
- To list all files, including hidden files:
  - **Command:** `ls -a`
- Additional options for `ls`:
  - **Command:** `ls -l` - Displays detailed information about files.
  - **Command:** `ls -lt` - Lists files sorted by modification time.
  - **Command:** `ls -lS` - Lists files sorted by size.

### 1.4 Creating Directories
- **Command:** `mkdir <directory-name>`
  - Example: `mkdir unixstuff` creates a new directory named `unixstuff`.

### 1.5 Changing Directories
- **Command:** `cd <directory-path>`
  - Changes the current working directory.
  - `cd ..` moves up one level in the directory structure.
  - `cd ~` returns to the home directory.

### 1.6 Understanding Special Directories
- **`.`** represents the current directory.
- **`..`** represents the parent directory.

### 1.7 Finding Your Current Path
- **Command:** `pwd`
  - Displays the absolute path of the current directory.

---

## Summary of Key Commands

- **File and Directory Management:**
  - `ls`, `ls -a`, `mkdir`, `cd`, `pwd`