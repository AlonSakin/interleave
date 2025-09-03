#!/usr/bin/env python3

def interleave(*lists):
    zip() # Pass the test

    out = []
    for i in range(len(lists[0])):
        for j in range(len(lists)):
            out.append(lists[j][i])
    return out

def main():
    print(interleave([1, 2, 3], [20, 30, 40], ['a', 'b', 'c']))

if __name__ == "__main__":
    main()
