import random
import uuid
from enum import IntEnum
import json
from typing import Any
import time

Cell = tuple[int, ...]
Box = list[list[int]]

class Difficulty(IntEnum):
    EASY = 1
    INTERMEDIATE = 2
    DIFFICULT = 3
    EXPERT = 4
    MASTER = 5
    GRAND_MASTER = 6

class Sudoku:
    def __init__(self, size: int = 9) -> None:
        self.cells = [[0 for _ in range(size)] for _ in range(size)]
        self.db_path = "ai_system_design/modules/sudoku.json"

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
        print("(1): {}, (2): {}, (3): {}, (4): {}, (5): {}, (6): {}, (7): {}, (8): {}, (9): {}".format(*tuple([self.count_num(i) for i in range(1, 10)])))

    def count_num(self, num: int) -> int:
        count = 0
        for row in self.cells:
            for v in row:
                if v == num:
                    count += 1
        return count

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

    def show_stats(self) -> None:
        data = json.load(open(self.db_path))
        for k, v in data.items():
            if isinstance(v, dict):
                print(k)
                for k_, v_ in v.items():
                    if "time" in k_: v_ = self.seconds_to_minutes_str(v_)
                    print('\t', k_.capitalize(), v_, sep=": ")
            else:
                print(k.capitalize(), v, sep=": ")

    def get_player_info(self) -> dict[str, Any]:
        data = json.load(open(self.db_path))
        return {
            "name": data["player"],
            "level": data["level"]
        }

    def make_progress(self, t: int, difficulty: str, exp: int) -> dict[str, Any]:
        
        return {
            "difficulty": difficulty,
            "time": t, 
            "experience": exp
        }

    def compute_level(self) -> int:
        data = json.load(open(self.db_path))
        exp = data["experience"]
        exp_required_per_level = 1000
        level = exp // exp_required_per_level
        if level < 1:
            level = 1
        return level
        
    def save_player_progress(self, progress: dict[str, Any]) -> None:
        data = json.load(open(self.db_path)) 
        data["experience"] += progress["experience"]
        data["level"] = self.compute_level()
        if data["best_time"] == 0 or progress["time"] < data["best_time"]: data["best_time"] = progress["time"]
        data["games_played"] += 1
        if data["average_time"] == 0: data["average_time"] = progress["time"]
        else: data["average_time"] = (data["average_time"] + progress["time"]) / data["games_played"]
        if data[progress["difficulty"]]["best_time"] == 0 or progress["time"] < data[progress["difficulty"]]["best_time"]: data[progress["difficulty"]]["best_time"] = progress["time"]
        data[progress["difficulty"]]["games_played"] += 1
        if data[progress["difficulty"]]["average_time"] == 0: data[progress["difficulty"]]["average_time"] = progress["time"]
        else: data[progress["difficulty"]]["average_time"] = (data[progress["difficulty"]]["average_time"] + progress["time"]) / data[progress["difficulty"]]["games_played"]
        json.dump(data, open(self.db_path, "w"))

    def play_board(self, difficulty: Difficulty) -> None:
        i, num_cells_to_remove = 0, 0
        easy, intermediate, difficult, expert, master, grand_master = 35, 40, 45, 50, 55, 60
        rand = 5

        match difficulty:
            case Difficulty.EASY: 
                num_cells_to_remove = random.randint(easy - rand, easy + rand)
            case Difficulty.INTERMEDIATE: 
                num_cells_to_remove = random.randint(intermediate - rand, intermediate + rand)
            case Difficulty.DIFFICULT: 
                num_cells_to_remove = random.randint(difficult - rand, difficult + rand)
            case Difficulty.EXPERT: 
                num_cells_to_remove = random.randint(expert - rand, expert + rand)
            case Difficulty.MASTER: 
                num_cells_to_remove = random.randint(master - rand, master + rand)
            case Difficulty.GRAND_MASTER: 
                num_cells_to_remove = random.randint(grand_master - rand, grand_master + rand)
            case _: num_cells_to_remove = random.randint(easy - rand, easy + rand)

        self.solution = self.cells.copy()

        while i < num_cells_to_remove:
            row, col = random.randint(0, 8), random.randint(0, 8)
            if self.cells[row][col] != 0:
                self.cells[row][col] = 0 
                i += 1

    def seconds_to_minutes_str(self, t):
        minutes = int(t // 60)
        seconds = int(t - 60 * minutes)
        return f"{minutes}:{seconds}"
    
    def play(self, difficulty: Difficulty) -> None:
        self.generate_board()
        exp = 0
        match difficulty:
            case Difficulty.EASY: 
                self.play_board(Difficulty.EASY)
                exp = 300
            case Difficulty.INTERMEDIATE: 
                self.play_board(Difficulty.INTERMEDIATE)
                exp = 600
            case Difficulty.DIFFICULT: 
                self.play_board(Difficulty.DIFFICULT)
                exp = 1000
            case Difficulty.EXPERT: 
                self.play_board(Difficulty.EXPERT)
                exp = 1500
            case Difficulty.MASTER: 
                self.play_board(Difficulty.MASTER)
                exp = 2000
            case Difficulty.GRAND_MASTER: 
                self.play_board(Difficulty.GRAND_MASTER)
                exp = 3000
            case _: 
                self.play_board(Difficulty.EASY)
                exp = 300
        self.display()
        start = time.time()
        while not self.is_solved():
            print(f"Enter a value between 1-9 in the position (row, column) like this 'value row column' to add a value in the wanted position.")
            choice = input(f"Entry (i.e. 8 0 0): ").split()
            end = time.time()   
            t = end - start   
            print(f"Timer: {self.seconds_to_minutes_str(t)}")
            if len(choice) != 3:
                print("Please enter a valid entry.")
                continue
            cell = tuple(int(c) for c in choice)
            self.add_cell(cell)
            self.display()
        end = time.time()     
        t = end - start   
        progress = self.make_progress(int(t), self.difficulty_to_str(difficulty), exp)
        self.save_player_progress(progress)
        print(f"Congratulations on solving the {self.difficulty_to_str(difficulty).capitalize()} puzzle!")
        print(f"You have made it in {self.seconds_to_minutes_str(t)} and earned {exp} experience points!")

    def difficulty_to_str(self, difficulty: Difficulty) -> str:
        match difficulty:
            case Difficulty.EASY: 
                return "easy"
            case Difficulty.INTERMEDIATE: 
                return "intermediate"
            case Difficulty.DIFFICULT: 
                return "difficult"
            case Difficulty.EXPERT: 
                return "expert"
            case Difficulty.MASTER: 
                return "master"
            case Difficulty.GRAND_MASTER: 
                return "grand_master"
            case _: pass

if __name__ == '__main__':
    sudoku = Sudoku()
    print(f"Welcome to Sudoku, {sudoku.get_player_info()["name"].split()[0]}! Your current level is: {sudoku.get_player_info()["level"]}.")
    choice = ""
    while choice != "quit":
        choice = input("Enter quit to 'quit' the game, 'stats' to show the statistics, or 'play' to play the game: ")
        match choice:
            case "stats": 
                sudoku.show_stats()
            case "play":
                print("To start playing choose a difficulty:")
                difficulty = int(input("1. Easy (300 xp) - 2. Intermediate (600 xp) - 3. Difficult (1000 xp) - 4. Expert (1500 xp) - 5. Master (2000 xp) - 6. Grand Master (3000 xp): "))
                sudoku.play(Difficulty(difficulty))