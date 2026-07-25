import random
import time

Cell = tuple[int, ...]
Box = list[list[int]]

class Board:
    def __init__(self, size: int = 9) -> None:
        self.cells = [[0 for _ in range(size)] for _ in range(size)]

    def display(self) -> None:
        for i, row in enumerate(self.cells):
            if i%3 == 0:
                print()
                for j, column in enumerate(row):
                    if j%3 == 0 and j != 0:
                        print(end="    ")
                    print(f"----", end="")
                print()
            print(end="| ")
            for j, column in enumerate(row):
                if j%3 == 0 and j != 0:
                    print(end=": | ")
                print(f"{column if column != 0 else ' '}", end=" | ")
            print()
            for j, column in enumerate(row):
                if j%3 == 0 and j != 0:
                    print(end="    ")
                print(f"----", end="")
            print()

    def add_cells(self, cells: list[Cell]) -> None:
        for cell in cells:
            self.add_cell(cell)

    def add_cell(self, cell: Cell) -> bool:
        if self.is_valid_cell(cell) and self.cells[cell[1]][cell[2]] == 0:
            self.cells[cell[1]][cell[2]] = cell[0]
            print(f'Added {cell[0]} to the ({cell[1]}, {cell[2]}) position successfully.')
            return True
        else:
            print(f'Error adding {cell[0]} to the ({cell[1]}, {cell[2]}) position because it is not valid.')
            return False

    def is_valid_cell(self, cell: Cell) -> bool:
        return self.is_row_valid(cell) and self.is_column_valid(cell) and self.is_box_valid(cell)

    def is_row_valid(self, cell: Cell) -> bool:
        value, row = cell[0], cell[1]
        for v in self.cells[row]:
            if value == v:
                print(f'Attempted cell addition failed because the value exists already in the same row.')
                return False
        return True

    def is_column_valid(self, cell: Cell) -> bool:
        value, column = cell[0], cell[2]
        for row in self.cells:
            if row[column] == value:
                print(f'Attempted cell addition failed because the value exists already in the same column.')
                return False
        return True

    def is_box_valid(self, cell: Cell) -> bool:
        value, box = cell[0], self.get_box(cell)
        for row in box:
            for v in row:
                if value == v:
                    print(f'Attempted cell addition failed because the value exists already in the same box.')
                    return False
        return True

    def get_box(self, cell: Cell) -> Box:
        row, column = cell[1], cell[2]
        if 0 <= row < 3:
            if 0 <= column < 3:
                return [row[0:3] for row in self.cells[0:3]]
            elif 3 <= column < 6:
                return [row[3:6] for row in self.cells[0:3]]
            elif 6 <= column < 9:
                return [row[6:6] for row in self.cells[0:3]]
        elif 3 <= row < 6:
            if 0 <= column < 3:
                return [row[0:3] for row in self.cells[3:6]]
            elif 3 <= column < 6:
                return [row[3:6] for row in self.cells[3:6]]
            elif 6 <= column < 9:
                return [row[6:9] for row in self.cells[3:6]]
        elif 6 <= row < 9:
            if 0 <= column < 3:
                return [row[0:3] for row in self.cells[6:9]]
            elif 3 <= column < 6:
                return [row[3:6] for row in self.cells[6:9]]
            elif 6 <= column < 9:
                return [row[6:9] for row in self.cells[6:9]]
        else:
            return self.cells

    def generate_board(self) -> None:
        while not self.is_solved():
            cell = (random.randint(1, 9), random.randint(0, 8), random.randint(0, 8))
            self.add_cell(cell)
            time.sleep(1)
            self.display()

    def is_solved(self) -> bool:
        for row in self.cells:
            for v in row:
                if v == 0:
                    return False
        return True


if __name__ == '__main__':
    board = Board()
    cells = [
        (1, 0, 0),
        (1, 0, 2),
        (1, 2, 0),
        (1, 2, 2),
        (1, 8, 8),
        (1, 4, 4)
    ]
    board.add_cells(cells)
    # board.generate_board()
    board.display()