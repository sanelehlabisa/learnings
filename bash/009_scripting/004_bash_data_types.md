# Bash Data Types

Bash has no strict types. Everything is text unless you use it as a number, array or associative array.

## Strings

Sequences of characters used to store text.

```bash
greeting="Hello"
name="Alice"
full_greeting="$greeting, $name!"
echo "$full_greeting"
# Hello, Alice!
```

Common string operations:

```bash
s="Hello, Alice"
echo "${#s}"             # 12        (length)
echo "${s:0:5}"          # Hello     (substring: start, length)
echo "${s/Alice/Bob}"    # Hello, Bob (replace)
```

## Numbers

Bash supports **integer** arithmetic natively, inside `$(( ))`.

```bash
num1=5
num2=10
sum=$((num1 + num2))
difference=$((num2 - num1))
product=$((num1 * num2))
quotient=$((num2 / num1))
echo "Sum: $sum, Difference: $difference, Product: $product, Quotient: $quotient"
# Sum: 15, Difference: 5, Product: 50, Quotient: 2
```

Also `%` for the remainder and `**` for powers:

```bash
echo $((7 % 2))   # 1
echo $((2 ** 3))  # 8
```

## Arrays

Store multiple values in one variable. Each element is accessed by an index, starting at `0`.

```bash
fruits=("apple" "banana" "cherry")
for fruit in "${fruits[@]}"; do
    echo "$fruit"
done
# apple
# banana
# cherry
```

```bash
echo "${fruits[0]}"      # apple     (one element)
echo "${#fruits[@]}"     # 3         (how many)
fruits+=("date")         # add an element
```

Always write `"${fruits[@]}"` with the quotes, or elements with spaces get split.

## Associative arrays

Use named keys instead of numbers, like a dictionary in other languages. They need `declare -A` (Bash 4+).

```bash
declare -A colors
colors[apple]="red"
colors[banana]="yellow"
colors[grape]="purple"
unset colors[banana]
echo "${colors[apple]}"
echo "${colors[grape]}"
# red
# purple
```

List the keys with `${!colors[@]}`.

## Limitations

Bash has no floating-point arithmetic. `$((7 / 2))` gives `3`. For decimals, use `bc` or `awk`:

```bash
echo "scale=2; 7/2" | bc
# 3.50
awk 'BEGIN {print 7/2}'
# 3.5
```

**Remember:** `$(( ))` is integers only.
