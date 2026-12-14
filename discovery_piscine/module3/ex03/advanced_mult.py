#!/usr/bin/env python3

table = 0
while table <= 10:
    line = "Table of " + str(table) + ":"
    i = 0
    while i <= 10:
        line = line + " " + str(table * i)
        i = i + 1
    print(line)
    table = table + 1