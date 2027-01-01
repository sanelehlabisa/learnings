#!/bin/bash
case $1 in
    [Yy]|[Yy]es)
        echo "You said yes"
        ;;
    [Nn]|[Nn]o)
        echo "You said no"
        ;;
esac
