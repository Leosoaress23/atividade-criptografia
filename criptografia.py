#!/usr/bin/env python3
# Shift-7 / Cifra de César
import sys

def shift7(text):
    res = []
    for ch in text:
        if 'a' <= ch <= 'z':
            res.append(chr((ord(ch) - ord('a') + 7) % 26 + ord('a')))
        elif 'A' <= ch <= 'Z':
            res.append(chr((ord(ch) - ord('A') + 7) % 26 + ord('A')))
        else:
            res.append(ch)
    return ''.join(res)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        text = ' '.join(sys.argv[1:])
    else:
        text = input("Digite a palavra/frase para cifrar: ")
    print(shift7(text))
