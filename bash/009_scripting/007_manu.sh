#!/bin/bash
case $1 in
    1) echo "Starting..." ;;
    2) echo "Stopping..." ;;
    3) echo "Restarting..." ;;
    *) echo "Choose 1, 2, or 3" ;;
esac