# Bash `cut` Command - Remove Sections from Lines

The `cut` command is used to remove sections from each line of files. It's a useful tool for extracting specific fields of data from a file or output stream.

## Example data

All examples below use the `004_example_data.txt` file. Fields are separated by a tab (the default for `cut`):

```bash
printf "Kai\tRefsnes\t30,Norway\nRobin\tSmith\t25,Denmark\nSienna\tDavis\t40,Germany\n" > 004_example_data.txt;
```

## Select a field: `-f`

The `-f` option selects which field to display, counting from 1:

```bash
cut -f<number> <filename>;
```

```bash
cut -f1 004_example_data.txt
# Kai
# Robin
# Sienna
```

Select several fields with a range (`-f1-2`) or a list (`-f2,3`):

```bash
cut -f1-2 004_example_data.txt
# Kai     Refsnes
# Robin   Smith
# Sienna  Davis
```

## Choose the separator: `-d`

The `-d` option allows you to choose what separates the fields:

```bash
cut -d'<separator>' -f<number> <filename>;
```

```bash
cut -d',' -f2 004_example_data.txt
# Norway
# Denmark
# Germany
```

Here the comma splits each line into two fields, so `-f2` is the country.

## Everything except: `--complement`

The `--complement` option shows all fields except the selected ones:

```bash
cut --complement -f1 <filename>;
```

```bash
cut --complement -f1 004_example_data.txt
# Refsnes  30,Norway
# Smith    25,Denmark
# Davis    40,Germany
```

`--complement` is a GNU option and is not available in the macOS `cut`.

## Select characters: `-c`

The `-c` option selects characters by position instead of fields:

```bash
cut -c1-3 004_example_data.txt
# Kai
# Rob
# Sie
```

**Remember:** `cut` uses a tab as the default separator. For other separators, add `-d`.

Reference: [GNU Coreutils: cut](https://www.gnu.org/software/coreutils/manual/html_node/cut-invocation.html).
