import random
import uuid
from enum import IntEnum

Cell = tuple[int, ...]
Box = list[list[int]]

class Level(IntEnum):
    EASY = 1
    INTERMEDIATE = 2
    DIFFICULT = 3
    EXPERT = 4
    MASTER = 5
    GRAND_MASTER = 6

class Sudoku:
    def __init__(self, size: int = 9) -> None:
        self.cells = [[0 for _ in range(size)] for _ in range(size)]

    def display(self) -> None:
        print(f"\nSoduku board #{uuid.uuid1()}")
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

    def is_solved(self) -> bool:
        for row in self.cells:
            for v in row:
                if v == 0:
                    return False
        return True

    def play_board(self, level: Level) -> None:
        i, num_cells_to_remove = 0, 0
        easy, intermediate, difficult, expert, master, grand_master = 35, 40, 45, 50, 55, 60
        rand = 5

        match level:
            case Level.EASY: num_cells_to_remove = random.randint(easy - rand, easy + rand)
            case Level.INTERMEDIATE: num_cells_to_remove = random.randint(intermediate - rand, intermediate + rand)
            case Level.DIFFICULT: num_cells_to_remove = random.randint(difficult - rand, difficult + rand)
            case Level.EXPERT: num_cells_to_remove = random.randint(expert - rand, expert + rand)
            case Level.MASTER: num_cells_to_remove = random.randint(master - rand, master + rand)
            case Level.GRAND_MASTER: num_cells_to_remove = random.randint(grand_master - rand, grand_master + rand)
            case _: num_cells_to_remove = random.randint(easy - rand, easy + rand)

        while i < num_cells_to_remove:
            row, col = random.randint(0, 8), random.randint(0, 8)
            if self.cells[row][col] != 0:
                self.cells[row][col] = 0 
                i += 1

    def play(self, level: Level) -> None:
        self.generate_board()
        match level:
            case Level.EASY: self.play_board(Level.EASY)
            case Level.INTERMEDIATE: self.play_board(Level.INTERMEDIATE)
            case Level.DIFFICULT: self.play_board(Level.DIFFICULT)
            case Level.EXPERT: self.play_board(Level.EXPERT)
            case Level.MASTER: self.play_board(Level.MASTER)
            case Level.GRAND_MASTER: self.play_board(Level.GRAND_MASTER)
            case _: self.play_board(Level.EASY)
        self.display()
        while not self.is_solved():
            for i, row in enumerate(self.cells):
                for j, v in enumerate(row):
                    if v == 0:
                        choice = int(input(f"Enter a value between 1-9 in the position ({i}, {j}) or 0 to go to the next one: "))
                        if choice != 0:
                            self.add_cell((choice, i, j))
        print("Congratulations on solving the puzzle!")

if __name__ == '__main__':
    print("Welcome to Sudoku, to start playing choose a difficulty:")
    level = int(input("1. Easy - 2. Intermediate - 3. Difficult - 4. Expert - 5. Master - 6. Grand Master: "))
    board = Sudoku()
    board.play(Level(level))
