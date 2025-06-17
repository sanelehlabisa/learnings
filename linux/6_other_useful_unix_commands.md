# Chapter 6: Other Useful UNIX Commands

This chapter introduces several useful UNIX commands that help manage system resources, handle file compression, and search for files efficiently.

## 6.1 Quota

The `quota` command displays the disk space usage and limits for users on the system. It is particularly useful on shared systems to monitor your disk usage.

- **Command:** `quota`
  - Displays your current disk usage and limits.

## 6.2 Disk Free (df)

The `df` command reports the amount of disk space used and available on filesystems. It provides a summary of disk usage for all mounted filesystems.

- **Command:** `df`
  - Displays disk space usage in kilobytes.
- **Command:** `df -h`
  - Displays disk space usage in a human-readable format (e.g., MB or GB).

## 6.3 Disk Usage (du)

The `du` command estimates and displays the disk space used by files and directories. It is useful for identifying which directories are consuming the most space.

- **Command:** `du *`
  - Displays the disk usage of all files and subdirectories in the current directory.
- **Command:** `du -sh *`
  - Displays a summary of disk usage for each item in a human-readable format.

## 6.4 Homeusage

The `homeusage` command provides a summary of disk usage in your home directory, sorted by size, making it easy to identify large files or directories.

- **Command:** `homeusage`
  - Displays disk usage for directories in your home directory in ascending order.

## 6.5 Gzip

The `gzip` command compresses files to save disk space. It creates a compressed version of the file with a `.gz` extension.

- **Command:** `gzip <file>`
  - Compresses the specified file.
- **Command:** `gunzip <file.gz>`
  - Decompresses a `.gz` file back to its original form.

## 6.6 File

The `file` command determines the type of data contained in a file. This is useful for identifying file types when the extension is not clear.

- **Command:** `file <filename>`
  - Displays the type of the specified file.

## 6.7 History

The `history` command displays a list of previously executed commands. It is helpful for recalling past commands without retyping them.

- **Command:** `history`
  - Displays the command history with line numbers.
- **Command:** `!<number>`
  - Repeats the command associated with the specified line number in the history.

## 6.8 Find

The `find` command searches for files and directories based on specified criteria, such as name, type, or modification date.

- **Command:** `find <path> -name <pattern>`
  - Example: `find . -name "*.txt"`
    - Searches for all `.txt` files in the current directory and subdirectories.

## 6.9 Locate

The `locate` command provides a fast way to search for files by querying a pre-built database of file locations. It is quicker than `find` but may not reflect recent changes immediately.

- **Command:** `locate <filename>`
  - Example: `locate example.txt`
    - Quickly finds the location of `example.txt`.

## 6.10 Wget

The `wget` command is a non-interactive network downloader that retrieves files from the web or FTP servers.

- **Command:** `wget <URL>`
  - Example: `wget http://example.com/file.txt`
    - Downloads the specified file from the given URL.
- **Command:** `wget -O <output-file> <URL>`
  - Example: `wget -O downloaded_file.txt http://example.com/file.txt`
    - Downloads the file and saves it with a specified name.

---

## Summary of Key Commands

- **Check Disk Quota:** `quota`
- **Disk Free Space:** `df` or `df -h`
- **Disk Usage:** `du *` or `du -sh *`
- **Home Directory Usage:** `homeusage`
- **Compress File:** `gzip <file>`
- **Decompress File:** `gunzip <file.gz>`
- **File Type:** `file <filename>`
- **Command History:** `history` or `!<number>`
- **Find Files:** `find <path> -name <pattern>`
- **Locate Files:** `locate <filename>`
- **Download Files:** `wget <URL>` or `wget -O <output-file> <URL>`