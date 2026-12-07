
class FoggyForest:
    def __init__(self, file_path):
        grid = []
        with open(file_path) as f:
            for line in f:
                grid.append(list(line.strip()))
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.grid = grid

    def max_square(self, row, col):
        return min(self.rows - row, self.cols - col)

    def is_square(self, row, col, size, shift=0):
        if self.grid[row][col + shift] != "#": return False
        if self.grid[row + size - shift][col] != "#": return False
        if self.grid[row + shift][col + size] != "#": return False
        if self.grid[row + size][col + size - shift] != "#": return False
        return True

    def count_squares(self, shift=False):
        count = 0
        for row in range(self.rows):
            for col in range(self.cols):
                # if self.grid[row][col] == "#":
                max_size = self.max_square(row, col)                
                for size in range(1, max_size):
                    if shift:
                        for s in range(0, size):
                            if self.is_square(row, col, size, s):
                                # print(f"Found square at ({row}, {col}) with size {size} and shift {s}")
                                count += 1
                    else:
                        if self.is_square(row, col, size):
                            # print(f"Found square at ({row}, {col}) with size {size}")
                            count += 1
        return count


def dont_be_square():
    forest = FoggyForest("input-day03.txt")
    print(f"Forest has {forest.count_squares()} squares")
    print(f"Forest has {forest.count_squares(shift=True)} squares, including shifted ones")


if __name__ == "__main__":
    dont_be_square()
