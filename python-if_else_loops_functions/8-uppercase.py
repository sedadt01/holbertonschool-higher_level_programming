#!/usr/bin/python3
def uppercase(str):
    for i in str:
        if 122 >= i >= 97:
            i = chr(ord(i) - 32)
        print(i, end="")
    print()
