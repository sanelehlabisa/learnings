# Bash Script

Bash scripts are files containing commands that you would otherwise run in the terminal. They automate tasks and make your work more efficient.

## Creating a script

Start with the **shebang** `#!` followed by the path to Bash, usually `/bin/bash`. It tells the system which program runs the file.

```bash
#!/bin/bash
# This script prints a greeting message
echo "Hello, World!"
```

## Save it to a file

```bash
printf '#!/bin/bash\n# This script prints a greeting message\necho "Hello, World!"\n' > 002_hello.sh;
```

## Run it

The file needs execute permission before you can run it directly:

```bash
chmod +x 002_hello.sh
./002_hello.sh
# Hello, World!
```

Without `chmod +x`, `./002_hello.sh` gives `Permission denied`. You can still run it through Bash:

```bash
bash 002_hello.sh
# Hello, World!
```

Use `./` because the current directory is not in your `PATH`.

## Using variables in scripts

Assign a value with `=` and **no spaces**. Read it with `$`.

```bash
#!/bin/bash
# Assign a value to a variable
name="World"
echo "Hello, $name!"
# Hello, World!
```

**Remember:** shebang first, `chmod +x`, then `./script.sh`.
