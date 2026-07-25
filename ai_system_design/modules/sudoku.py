import random
import uuid

Cell = tuple[int, ...]
Box = list[list[int]]

class Board:
    def __init__(self, size: int = 9) -> None:
        self.cells = [[0 for _ in range(size)] for _ in range(size)]

    def display(self) -> None:
        print(f"Soduku board #{uuid.uuid1()}")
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
        row, col = cell[1], cell[2]
        row_i_slice, row_j_slice = row // 3 * 3, (row // 3 + 1) * 3 
        col_i_slice, col_j_slice = col // 3 * 3, (col // 3 + 1) * 3 
        return [row[col_i_slice:col_j_slice] for row in self.cells[row_i_slice:row_j_slice]]

    def backtrack(self, row: int, col: int) -> bool:
        if row == 9:
            return True

        if self.cells[row][col] != 0:
            return self.backtrack(row + 1, 0) if col == 8 else self.backtrack(row, col + 1)

        nums = list(range(1, 10))
        random.shuffle(nums)
        
        for num in nums:
            if self.is_valid_cell((num, row, col)):
                self.cells[row][col] = num
                if self.backtrack(row, col):
                    return True
                self.cells[row][col] = 0

        return False

    def generate_board(self) -> None:
        self.backtrack(0, 0)
        self.display()

    def is_solved(self) -> bool:
        for row in self.cells:
            for v in row:
                if v == 0:
                    return False
        return True


if __name__ == '__main__':
    board = Board()
    board.generate_board()
    # board.display()