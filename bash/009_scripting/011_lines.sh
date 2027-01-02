#!/bin/bash
while IFS= read -r line; do
    echo "Name: $line"
done < 011_names.txt
