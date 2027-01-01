#!/usr/bin/python3
for i in range(97, 123):
    a = chr(i)
    if a == "q" or a == "e":
        continue
    print("{}".format(a), end="")
