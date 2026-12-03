from collections import Counter

def figure_it_out():
    '''
    Using a given input, find the 3 most common IDs in the list and return
    the multiplication of those 3 IDs.
    '''
    input = open("input-day01.txt").read().splitlines()
    count = Counter(input)
    most_common = count.most_common(3)
    print(f"Most common numbers:")
    result = 1
    for num in most_common:
        print(f"  {num[0]}: count of {num[1]}")
        result *= int(num[0])
    print(f"Result: {result}")
    least_common = count.most_common()[:-4:-1]
    print(f"Least common numbers:")
    result_least = 1
    for num in least_common:
        print(f"  {num[0]}: count of {num[1]}")
        result_least *= int(num[0])
    print(f"Result of least common numbers: {result_least}")

if __name__ == "__main__":
    figure_it_out()