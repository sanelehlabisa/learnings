# Chapter 5: File Permissions and Process Management

Understanding file permissions and process management is crucial for maintaining security and efficiency in a Linux environment. This chapter covers how to view and change file permissions, manage processes, and handle jobs.

## 5.1 Viewing File and Directory Permissions

In Linux, every file and directory has associated permissions that determine who can read, write, or execute them. To view these permissions, use the `ls -l` command.

- **Command:** `ls -l`
  - Displays a detailed list of files and directories, including permissions, ownership, and timestamps.
  
The output format includes:
- The first character indicates the type (`d` for directory, `-` for file).
- The next nine characters represent the permissions for the owner, group, and others:
  - `r` - Read permission
  - `w` - Write permission
  - `x` - Execute permission

Example output:
-rwxr-xr-- 1 user group 1234 Jan 01 12:00 example.txt

## 5.2 Changing Access Rights (chmod)

The `chmod` command is used to change the permissions of files and directories. Only the owner of a file can modify its permissions.

### Symbolic Mode
- **Command:** `chmod [who][operation][permissions] <file>`
  - **Who:** `u` (user), `g` (group), `o` (others), `a` (all)
  - **Operation:** `+` (add), `-` (remove), `=` (set exact permissions)
  - **Permissions:** `r` (read), `w` (write), `x` (execute)

Example:
- **Command:** `chmod u+x script.sh`
  - Adds execute permission for the user on `script.sh`.

### Numeric Mode
Permissions can also be set using a three-digit octal number, where each digit represents the permissions for user, group, and others, respectively.

- **Command:** `chmod 755 <file>`
  - Sets permissions to `rwxr-xr-x` (read, write, execute for user; read, execute for group and others).

## 5.3 Processes and Jobs

A process is an executing instance of a program, identified by a unique Process ID (PID). To view running processes, use the `ps` command.

- **Command:** `ps`
  - Displays a snapshot of current processes.
- **Command:** `ps aux`
  - Provides detailed information about all running processes.

## 5.4 Listing Suspended and Background Processes

To manage jobs in the terminal, you can suspend and background processes. Use the `jobs` command to list current jobs.

- **Command:** `jobs`
  - Lists all jobs along with their status (running, suspended).

To move a foreground job to the background:
- **Command:** `bg %<job_number>`
  - Example: `bg %1` moves job number 1 to the background.

## 5.5 Killing a Process

Sometimes, it may be necessary to terminate a process that is not responding. You can kill processes using the `kill` command.

- **Command:** `kill <PID>`
  - Sends a termination signal to the process with the specified PID.

To forcefully kill a process:
- **Command:** `kill -9 <PID>`
  - This sends a SIGKILL signal, which cannot be ignored by the process.

You can also kill jobs using their job number:
- **Command:** `kill %<job_number>`
  - Example: `kill %1` kills job number 1.

---

## Summary of Key Commands

- **View Permissions:** `ls -l`
- **Change Permissions (Symbolic):** `chmod u+x <file>`
- **Change Permissions (Numeric):** `chmod 755 <file>`
- **View Processes:** `ps` or `ps aux`
- **List Jobs:** `jobs`
- **Move Job to Background:** `bg %<job_number>`
- **Kill Process by PID:** `kill <PID>`
- **Force Kill Process:** `kill -9 <PID>`