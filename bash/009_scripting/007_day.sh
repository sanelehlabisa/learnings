#!/bin/bash
case $1 in
    Mon|Tue|Wed|Thu|Fri)
        echo "Weekday"
        ;;
    Sat|Sun)
        echo "Weekend"
        ;;
    *)
        echo "Not a day"
        ;;
esac
