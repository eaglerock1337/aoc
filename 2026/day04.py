EXAMPLES = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]


def import_data(file_path):
    with open(file_path) as f:
        return f.read().splitlines()


def import_single_line(file_path):
    with open(file_path) as f:
        return f.read().replace("\n", "")


def get_smallest_instruction(string, debug=False):
    for l in range(1, len(string)+1):
        valid = True
        substring = list(string[:l])
        for i, character in enumerate(string):
            if debug:
                print(f"i: {i}, character: {character}, substring: {substring}")
            if character == "?":
                continue
            elif substring[i % l] == "?":
                substring[i % l] = character
            elif substring[i % l] != character:
                valid = False
                break
        if valid:
            return "".join(substring)
    raise ValueError(f"Could not find a valid instruction for string: {string}")


def do_the_string_thing(input_string):
    total = 0
    for line in input_string:
        total += len(get_smallest_instruction(line))
    return total


if __name__ == "__main__":
    data = import_data("input-day04.txt")
    print(f"Total length of smallest instructions: {do_the_string_thing(data)}")    
    for line in EXAMPLES:
        print(f"Smallest instruction for {line}: {get_smallest_instruction(line)}")
    broken_example = "yoob?o"
    broken_example = "ry?yv"
    print(f"debugging for {broken_example}: {get_smallest_instruction(broken_example, debug=True)}")
    part2_data = import_single_line("input-day04.txt")
    part2_result = get_smallest_instruction(part2_data)
    print(f"Smallest instruction for part 2 data: {part2_result}, length: {len(part2_result)}")
