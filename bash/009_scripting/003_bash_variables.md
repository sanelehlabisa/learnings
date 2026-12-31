# Bash Variables

Variables store data that you can use and change throughout your script or terminal session. Bash variables are untyped, meaning they can hold any type of data.

## Declaring variables

Assign a value to a name with **no spaces** around the `=`. Read the value by prefixing the name with `$`.

- `variable_name=value`
- `$variable_name`

```bash
name="John Doe"
echo "Hello, $name!"
number=42
echo "The number is $number"
# Hello, John Doe!
# The number is 42
```

A space breaks it: `x = 5` runs a command called `x`.

## Quotes

- Double quotes `"..."` — variables are expanded.
- Single quotes `'...'` — everything is literal.

```bash
echo "Hello, $name!"   # Hello, John Doe!
echo 'Hello, $name!'   # Hello, $name!
```

Use `${name}` when text follows the variable:

```bash
echo "${name}Jr"
# John DoeJr
```

## Environment variables

Special variables that affect how processes run. They store system-wide values, such as the location of executables or the default editor.

```bash
echo "Your PATH is $PATH"
echo "$HOME"
```

A normal variable is not passed to other programs. Use `export` to share it with child processes:

```bash
export EDITOR=nano
```

## Local vs global variables

- **Global** — available anywhere in the script. This is the default, even inside a function.
- **Local** — only available inside the function where it is declared with `local`.

```bash
my_function() {
    local local_var="I am local"
    echo "$local_var"
}
my_function
# I am local
echo "[$local_var]"
# []
```

## Common operations

```bash
# Concatenation
greeting="Hello, "
name="World"
echo "$greeting$name"
# Hello, World

# Arithmetic
num1=5
num2=10
sum=$((num1 + num2))
echo "The sum is $sum"
# The sum is 15
```

**Remember:** always quote your variables (`"$name"`) so values with spaces stay together.
