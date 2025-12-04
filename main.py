MAX_NO = 99

def main():
    current = 50
    output = 0

    with open("input.txt", 'r') as file:
        for line in file:
            line = line.strip()
            i = int(line[1:]) % 100
            if line[0] == "L":
                current = current - i
            else:
                current = current + i

            if current < 0:
                current = MAX_NO + current + 1
            elif current > 99:
                current = (current - MAX_NO) - 1

            if current == 0:
                output += 1

            #print(f"{line}, {current}, {output}")
 
    print(output)

        


if __name__ == "__main__":
    main()
