# Git Bash Notes

## The `ls` command

List directory contents.

- `ls` — list files and folders.
- `ls -l` — show details, including permissions.
- `ls -a` — include hidden files.
- `ls -lh` — show details with readable file sizes.
- `ls -lt` — sort by modification time, newest first.
- `ls -S` — sort by size, largest first.
- `ls -R` — include subdirectory contents.
- `ls -la` — combine flags: details and hidden files.

## The `cd` command

Change the current directory.

- `cd folder` — enter a folder.
- `cd ..` — move up one level.
- `cd ~` or `cd` — go to the home directory.
- `cd -` — return to the previous directory.
- `cd /` — go to the root directory.
- `cd folder && ls` — enter the folder, then list its contents if successful.

## The `pwd` command

- `pwd` — print the current directory path.
- `pwd -P` — show the physical path, resolving symbolic links.

## The `echo` command

Display text.

- `echo "Hello"` — print text.
- `echo -n "Hello"` — print without a trailing newline.
- `echo -e "Hello\nWorld"` — interpret `\n` as a newline.

## The `cat` command

Display or combine files.

- `cat file.txt` — show file contents.
- `cat -n file.txt` — number each line.
- `cat -s file.txt` — hide repeated blank lines in the output.
- `cat first.txt second.txt > combined.txt` — combine files; overwrite the output file.

## The `cp` command

Copy files and directories.

- `cp file.txt folder/` — copy a file.
- `cp -r source/ destination/` — copy a directory and its contents.
- `cp -i file.txt folder/` — ask before overwriting.
- `cp -u file.txt folder/` — copy if the destination file is missing or older.
- `cp *.txt folder/` — copy all matching `.txt` files.

## The `mv` command

Move or rename files and directories.

- `mv file.txt folder/` — move a file.
- `mv old.txt new.txt` — rename a file.
- `mv -i file.txt folder/` — ask before overwriting.

## The `rm` command

Remove files and directories.

- `rm file.txt` — remove a file.
- `rm -r folder/` — remove a folder and its contents.
- `rm -i file.txt` — ask before removing.
- `rm -f file.txt` — remove without prompting; ignore missing files.

## The `touch` command

Create empty files or update timestamps.

- `touch file.txt` — create a file or update its timestamps without changing its contents.
- `touch -c file.txt` — update timestamps only if the file exists.

## The `mkdir` command

Create directories.

- `mkdir folder` — create a folder.
- `mkdir -p parent/child` — create parent folders as needed.

## Getting help

- `man command` — open the manual, if installed.
- `ls --help` — show command options.
- `help cd` — show help for a Bash built-in.

## The `alias` command

Create shortcuts.

- `alias ll='ls -lah'` — create an alias for this session.

To keep the alias, open `~/.bashrc`:

```bash
nano ~/.bashrc
```

Add this line, then save and exit:

```bash
alias ll='ls -lah'
```

Apply the changes:

```bash
source ~/.bashrc
```

## The `unalias` command

- `unalias ll` — remove an alias from this session.
- Remove its line from `~/.bashrc` to stop loading it in future sessions.

## A few useful extras

- `grep "text" file.txt` — show lines matching the text.
- `less file.txt` — read a long file; press `q` to quit.
- `history` — show previous commands.
- Quote paths containing spaces: `cd "My Folder"`.
