def main():
    input = {}
    with open("1_in.txt", "r", encoding="utf-8") as file:
        for line in file:
            num = int(line.strip())
            input[num] = input.get(num, 0) + 1
    sorted_input = list(sorted(input.items(), key=lambda item: item[1], reverse=True))
    a = sorted_input[-1][0]
    b = sorted_input[-2][0]
    c = sorted_input[-3][0]
    print(a*b*c)


if __name__ == '__main__':
    main()