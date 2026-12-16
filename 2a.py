def main():
    mydict = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }

    ln = ""
    with open("2_in.txt") as f:
        ln = f.readline()

    current = 1
    travel = 0

    for c in ln:
        if mydict[c] == current:
            travel += 6
        elif mydict[c] > current:
            travel += mydict[c] - current
        else:
            travel += 6 - (current - mydict[c])
        current = mydict[c]

    print(travel)

if __name__ == '__main__':
    main()