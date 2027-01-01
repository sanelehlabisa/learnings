#!/bin/bash
case $1 in
    *.jpg|*.png)
        echo "Image file"
        ;;
    *.txt)
        echo "Text file"
        ;;
    *)
        echo "Other file"
        ;;
esac