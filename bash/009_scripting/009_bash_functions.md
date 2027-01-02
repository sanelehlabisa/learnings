# Bash Functions

## Defining Functions

A function is defined by a name followed by parentheses, and the function body is enclosed in curly braces. It is good practice to use descriptive names for functions.

- Example: Define a Function
```bash
my_function() {
    echo "Hello, World!"
}
```

## Calling Functions

In Bash a function is called by using its name (no parentheses). It can be called multiple times, which helps reuse code.

A function must be **defined before** it is called.

- Example: Call a Function
```bash
my_function
# Hello, World!
```

## Advanced Function Features

Functions can accept arguments, return values and use local variables. Inside a function, `$1` is the first argument, `$2` is the second and so on. Local variables are marked with the `local` keyword, making them exist only inside the function.

- Example: Advanced Function Features
```bash
greet() {
    local name=$1
    echo "Hello, $name"
}
greet "Alice"
# Hello, Alice
```

- Example: Return Values

`echo` the result, then capture it with `$( )`:

```bash
add() {
    local sum=$(($1 + $2))
    echo $sum
}
result=$(add 5 3)
echo "The sum is $result"
# The sum is 8
```

## Return Status: `return`

`return` does not return data. It sets the function's **exit status** (`0` means success, anything else means failure, max `255`), which you read with `$?` or use in an `if`.

- Example: Return Status
```bash
is_even() {
    if (( $1 % 2 == 0 )); then
        return 0
    else
        return 1
    fi
}

is_even 4 && echo "4 is even"
is_even 3 || echo "3 is not even"
# 4 is even
# 3 is not even
```

**Remember:** use `echo` + `$( )` to get a value out, and `return` for success or failure.
