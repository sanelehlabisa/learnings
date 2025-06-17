# Chapter 10: Summary of Commands Used in This Tutorial

This chapter summarizes the essential commands covered throughout the tutorial, serving as a quick reference for managing files, directories, processes, and more in a UNIX-like environment.

## A.5 Summary of Commands

| Command                           | Description                                                   |
|-----------------------------------|---------------------------------------------------------------|
| `ls`                              | List files and directories                                    |
| `ls -a`                           | List all files and directories (including hidden ones)        |
| `mkdir <directory>`               | Make a new directory                                          |
| `cd <directory>`                  | Change to the named directory                                 |
| `cd`                              | Change to the home directory                                  |
| `cd ~`                            | Change to the home directory                                  |
| `cd ..`                           | Change to the parent directory                                |
| `pwd`                             | Display the path of the current directory                     |
| `cp <file1> <file2>`              | Copy `file1` and call it `file2`                              |
| `mv <file1> <file2>`              | Move or rename `file1` to `file2`                             |
| `rm <file>`                       | Remove a file                                                 |
| `rmdir <directory>`               | Remove a directory                                            |
| `cat <file>`                      | Display or concatenate a file                                 |
| `less <file>`                     | Display a file one page at a time                             |
| `head <file>`                     | Display the first few lines of a file                         |
| `tail <file>`                     | Display the last few lines of a file                          |
| `grep 'keyword' <file>`           | Search a file for keywords                                    |
| `wc <file>`                       | Count number of lines/words/characters in a file              |
| `command > <file>`                | Redirect standard output to a file                            |
| `command 2> <file>`               | Redirect standard error to a file                             |
| `command >> <file>`               | Append standard output to a file                              |
| `command < <file>`                | Redirect standard input from a file                           |
| `command1 | command2`             | Pipe the output of `command1` to the input of `command2`      |
| `cat <file1> <file2> > <file0>`   | Concatenate `file1` and `file2` to `file0`                    |
| `sort`                            | Sort data                                                     |
| `who`                             | List users currently logged in                                |
| `*`                               | Match any number of characters                                |
| `?`                               | Match one character                                           |
| `man <command>`                   | Read the online manual page for a command                     |
| `whatis <command>`                | Brief description of a command                                |
| `apropos <keyword>`               | Match commands with keyword in their man pages                |
| `ls -lag`                         | List access rights for all files                              |
| `chmod [options] <file>`          | Change access rights for the named file                       |
| `command &`                       | Run command in the background                                 |
| `^C`                              | Kill the job running in the foreground                        |
| `^Z`                              | Suspend the job running in the foreground                     |
| `bg`                              | Background the suspended job                                  |
| `jobs`                            | List current jobs                                             |
| `fg %1`                           | Bring job number 1 to the foreground                          |
| `kill %1`                         | Kill job number 1                                             |
| `ps`                              | List current processes                                        |
| `kill <PID>`                      | Kill process with specified PID                               |

---

This summary serves as a quick reference guide for the essential commands discussed in this tutorial. Familiarizing yourself with these commands will enhance your efficiency in using the command line in UNIX-like systems.