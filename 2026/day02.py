from collections import Counter
from webbrowser import get


def next_color_distance(current_color, next_color):
    '''
    Given a color (r, o, y, g, b, or v), return the distance to the next
    waypoint of that color on a never-ending sequence in ROYGBV order.
    The current and next waypoint colors can be the same.
    '''
    colors = "roygbv" * 2
    current_index = colors.index(current_color)
    remaining_colors = colors[current_index+1:]
    next_index = remaining_colors.index(next_color)
    return next_index + 1


def get_distance(commands):
    total_distance = 0
    current = "r"
    for command in list(commands):
        total_distance += next_color_distance(current, command)
        current = command
    return total_distance


def make_longest_run_string(commands):
    counts = Counter(commands)
    current = "r"
    new_command = "r" * counts["r"]
    del counts["r"]

    while len(counts) > 0:
        max_length = 0
        last_color = "r"
        new_color = "r"
        for color in counts.keys():
            length = next_color_distance(last_color, color)
            if length > max_length:
                max_length = length
                new_color = color
        new_command += new_color * counts[new_color]
        del counts[new_color]
        last_color = new_color
    return new_command


if __name__ == "__main__":
    command = open("input-day02.txt").read().splitlines()[0]
    print(f"Part 1 total distance: {get_distance(command)}")

    new_command = make_longest_run_string(command)
    print(f"Part 2 longest run string: {get_distance(new_command)}")



