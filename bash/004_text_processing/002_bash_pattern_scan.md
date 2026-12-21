# Bash `awk` - Pattern Scanning and Processing Language

The `awk` command is powerful for text processing. It is useful for handling text files, data extraction and reporting.

`awk` splits each line into fields: `$1` is the first field, `$2` the second, and so on. `$0` is the whole line.

## Example data

Create a small CSV file:

```bash
cat > 002_example_data.csv << 'EOF'
id,Created,Amount,Currency,Description,Customer
1,2024-11-01,100,USD,Payment,John Doe
2,2024-11-02,200,EUR,Refund,Jane Smith
3,2024-11-03,150,USD,Purchase,Emily Davis
4,2024-11-04,175,GBP,Subscription,Michael Brown
EOF
```

## Print a column

Print the first column of a CSV file:

```bash
awk -F"," '{print $1}' <filename>;
```

```bash
awk -F"," '{print $1}' 002_example_data.csv
# id
# 1
# 2
# 3
# 4
```

## Field separator: `-F`

The `-F` option lets you define the field separator for processing data. The default is whitespace.

```bash
echo "2024-11-01" | awk -F"-" '{print $3 "/" $2 "/" $1}'
# 01/11/2024
```

## Variables: `-v`

The `-v` option lets you assign a variable to be used within the `awk` script:

```bash
awk -F"," -v var="Amount:" '{print var, $3}' <filename>;
```

```bash
awk -F"," -v var="Amount:" 'NR>1 {print var, $3}' 002_example_data.csv
# Amount: 100
# Amount: 200
# Amount: 150
# Amount: 175
```

`NR` is the current line number, so `NR>1` skips the header.

## Calculate a sum

A complex data manipulation task: calculate the sum of the Amount column.

```bash
awk -F"," '{sum += $3} END {print sum}' <filename>;
```

```bash
awk -F"," 'NR>1 {sum += $3} END {print sum}' 002_example_data.csv
# 625
```

- `{sum += $3}` — runs on every line, adding column 3 to `sum`.
- `END {...}` — runs once, after the last line.

## Filter rows

Put a condition before the braces to run the action only on matching lines.

```bash
awk -F"," '$4 == "USD" {print $6}' 002_example_data.csv
# John Doe
# Emily Davis
```

**Remember:** the structure is `awk 'condition {action}'`. Quote the whole script in single quotes so the shell does not touch `$1`.

Reference: [GNU awk manual](https://www.gnu.org/software/gawk/manual/gawk.html).
