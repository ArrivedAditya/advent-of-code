import re

def find_repeating_pattern(s):
    # Pattern: Captures the smallest repeating unit followed by one or more repetitions of it.
    match = re.search(r'^(\d+)\1+$', s)
    
    if match:
        # The repeating unit is the content of the first capturing group
        # The entire repeated section is the full match
        return int(match.group(0))
    else:
        return 0

def main():
    current = ""
    final = ""
    matched = 0
    found = 0
    with open("input.txt", 'r') as file:
        line = file.read().strip().split(",")
        for data in line:
            data = data.split("-")
            #print(data)
            found = find_repeating_pattern(data[0])
            matched += found
            #print(found)
            current = int(data[0])
            final = int(data[1])
            for i in range(1, (final - current)):
                j = current + i
                found = find_repeating_pattern(str(j))
                matched += found
            #    print(found)
            found = find_repeating_pattern(data[1])
            matched += found
            #print(found)
        print(matched)
            




        


if __name__ == "__main__":
    main()
