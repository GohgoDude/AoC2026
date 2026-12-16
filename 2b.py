def main():
    mydict = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
    }

    # inverted dictionary to lookup letters using numbers
    # ex: inv_mydict[1] returns r
    inv_mydict = {v: k for k, v in mydict.items()}

    ln = ""
    with open("2_in.txt") as f:
        ln = f.readline()

    current = 1
    travel = 0

    counts = {}

    # count all occurrences of each letter in the input
    for c in ln:
        counts[mydict[c]] = counts.get(mydict[c], 0) + 1
    
    # sort (letter, occurence) tuples by key = letter
    sorted_counts = list(sorted(counts.items(), key=lambda item:item[0]))

    # algorithm:
    # maximize travel distance by adding smallest letter*occurence to string
    # then each letter*occurence in reverse order (largest to smallest excluding first)

    new_ln = inv_mydict[sorted_counts[0][0]] * sorted_counts[0][1]

    for i in range(len(sorted_counts)-1, 0, -1):
        new_ln += inv_mydict[sorted_counts[i][0]] * sorted_counts[i][1]

    # run same algorithm from 2a.py to get distance

    for c in new_ln:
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