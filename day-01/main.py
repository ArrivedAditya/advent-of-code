MAX_NO = 99

def main():
    current = 50
    previous = 0
    output = 0
    final = 0

    with open("input.txt", 'r') as file:
        for line in file:
            line = line.strip()
            i = int(line[1:]) % 100
            final += int(line[1:]) // 100
            previous = current
            if line[0] == "L":
                current = current - i
            else:
                current = current + i

            if current < 0:
                current = MAX_NO + current + 1
                if previous != 0 and current != 0:
                    final += 1
            elif current > 99:
                current = (current - MAX_NO) - 1
                if previous != 0 and current != 0:
                    final += 1

            if current == 0:
                output += 1

            #print(f"{line}, {current}, {output}, {final}")
 
    print(f"{output}, {final + output}")

        


if __name__ == "__main__":
    main()
