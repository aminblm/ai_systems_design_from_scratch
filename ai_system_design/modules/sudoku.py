import random
import uuid
from enum import IntEnum
import json
from typing import Any
import time
from dataclasses import dataclass

DB_PATH = "ai_system_design/modules/sudoku.json"

@dataclass(frozen=True)
class Move:
    value: int
    row: int
    column: int
    
Box = list[list[int]]

DIFFICULTY_XP = [300, 600, 1000, 1500, 2000, 3000]
DIFFICULTY_CELLS_TO_REMOVE = list(range(35, 61, 5))
REMOVE_RANDOM = 5

class Difficulty(IntEnum):
    EASY = 1
    INTERMEDIATE = 2
    DIFFICULT = 3
    EXPERT = 4
    MASTER = 5
    GRAND_MASTER = 6

def seconds_to_minutes_str(t: float):
    minutes = int(t // 60)
    seconds = int(t - 60 * minutes)
    return f"{minutes}:{seconds}"


class SudokuDB:
    def __init__(self, db_path: str = DB_PATH) -> None:
        self.db_path = db_path

    def get_db(self):
        return json.load(open(self.db_path))

    def make_progress(self, t: int, difficulty: str, xp: int) -> dict[str, Any]:
        return {
            "difficulty": difficulty,
            "time": t, 
            "experience": xp
        }

    def get_player_info(self) -> dict[str, Any]:
        data = json.load(open(self.db_path))
        return {
            "name": data["player"],
            "level": data["level"]
        }

    def compute_level(self) -> int:
        data = json.load(open(self.db_path))
        xp = data["experience"]
        xp_required_per_level = 1000
        level = xp // xp_required_per_level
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
    

class SudokuEngine:
    def __init__(self, size: int = 9) -> None:
        self.cells = [[0 for _ in range(size)] for _ in range(size)]

    def make_moves(self, moves: list[Move]) -> None:
        for move in moves:
            self.make_move(move)

    def make_move(self, move: Move) -> bool:
        if self.is_valid_move(move) and self.cells[move.row][move.column] == 0:
            self.cells[move.row][move.column] = move.value
            return True
        else: return False

    def is_valid_move(self, move: Move) -> bool:
        return self.is_row_valid(move) and self.is_column_valid(move) and self.is_box_valid(move)

    def is_row_valid(self, move: Move) -> bool:
        for v in self.cells[move.row]:
            if v == move.value:
                return False
        return True

    def is_column_valid(self, move: Move) -> bool:
        for row in self.cells:
            if row[move.column] == move.value:
                return False
        return True

    def is_box_valid(self, move: Move) -> bool:
        for row in self.get_box(move):
            for v in row:
                if move.value == v:
                    return False
        return True

    def get_box(self, move: Move) -> Box:
        row_i_slice, row_j_slice = move.row // 3 * 3, (move.row // 3 + 1) * 3 
        col_i_slice, col_j_slice = move.column // 3 * 3, (move.column // 3 + 1) * 3 
        return [row[col_i_slice:col_j_slice] for row in self.cells[row_i_slice:row_j_slice]]

    def backtrack(self, row: int, col: int) -> bool:
        if row == 9:
            return True

        if self.cells[row][col] != 0:
            return self.backtrack(row + 1, 0) if col == 8 else self.backtrack(row, col + 1)

        values = list(range(1, 10))
        random.shuffle(values)

        for value in values:
            if self.is_valid_move(Move(*(value, row, col))):
                self.cells[row][col] = value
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
        
    
class SudokuGame:
    def __init__(self, size: int = 9, db_path: str = DB_PATH) -> None:
        self.sudoku_engine = SudokuEngine(size)
        self.sudoku_db = SudokuDB(db_path)

    def show_stats(self) -> None:
        data = self.sudoku_db.get_db()
        for k, v in data.items():
            if "time" in k: v = seconds_to_minutes_str(v)
            if isinstance(v, dict):
                print(k)
                for k_, v_ in v.items():
                    if "time" in k_: v_ = seconds_to_minutes_str(v_)
                    print('\t', k_.capitalize(), v_, sep=": ")
            else:
                print(k.capitalize(), v, sep=": ")

    def count_values(self, num: int) -> int:
            count = 0
            for row in self.sudoku_engine.cells:
                for v in row:
                    if v == num:
                        count += 1
            return count

    def display_board(self) -> None:
            print(f"\nSoduku board #{uuid.uuid1()}")
            for i, row in enumerate(self.sudoku_engine.cells):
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
            print("(1): {}, (2): {}, (3): {}, (4): {}, (5): {}, (6): {}, (7): {}, (8): {}, (9): {}".format(*tuple([self.count_values(i) for i in range(1, 10)])))

    def play(self, difficulty: Difficulty) -> None:
        self.make_difficulty_board(difficulty)
        self.display_board()
        start = time.time()
        while not self.sudoku_engine.is_solved():
            print(f"Enter a value between 1-9 in the position (row, column) like this 'value row column' to add a value in the wanted position.")
            choice = input(f"Move (i.e. 8 0 0): ").split()
            if len(choice) != 3:
                print("Please enter a valid move.")
                continue
            self.display_board()
            print(f"Timer: {seconds_to_minutes_str(time.time() - start)}")
            move = Move(*tuple(int(c) for c in choice))
            if self.sudoku_engine.make_move(move):
                print(f'Added {move.value} to the ({move.row}, {move.column}) position successfully.')
            else:
                print(f'Error adding {move.value} to the ({move.row}, {move.column}) position because it is not valid.')
        game_time = time.time() - start   
        progress = self.sudoku_db.make_progress(int(game_time), difficulty.name.lower(), DIFFICULTY_XP[difficulty.value - 1])
        self.sudoku_db.save_player_progress(progress)
        print(f"Congratulations on solving the {difficulty.name.lower().capitalize()} puzzle!")
        print(f"You have made it in {seconds_to_minutes_str(game_time)} minutes and earned {DIFFICULTY_XP[difficulty.value - 1]} experience points!") 

    def make_difficulty_board(self, difficulty: Difficulty) -> None:
        self.sudoku_engine.generate_board()
        self.solution = self.sudoku_engine.cells.copy()
        num_cells_to_remove = random.randint(
            DIFFICULTY_CELLS_TO_REMOVE[difficulty.value - 1] - REMOVE_RANDOM, 
            DIFFICULTY_CELLS_TO_REMOVE[difficulty.value - 1] + REMOVE_RANDOM
        )
        i = 0
        while i < num_cells_to_remove:
            row, col = random.randint(0, 8), random.randint(0, 8)
            if self.sudoku_engine.cells[row][col] != 0:
                self.sudoku_engine.cells[row][col] = 0 
                i += 1

    def start(self) -> None:
        print(f"Welcome to Sudoku, {self.sudoku_db.get_player_info()["name"].split()[0]}! Your current level is: {self.sudoku_db.get_player_info()["level"]}.")
        choice = ""
        while choice != "quit":
            choice = input("Enter quit to 'quit' the game, 'stats' to show the statistics, or 'play' to play the game: ")
            match choice:
                case "stats": 
                    self.show_stats()
                case "play":
                    print("To start playing choose a difficulty:")
                    difficulty = int(input("1. Easy (300 xp) - 2. Intermediate (600 xp) - 3. Difficult (1000 xp) - 4. Expert (1500 xp) - 5. Master (2000 xp) - 6. Grand Master (3000 xp): "))
                    self.play(Difficulty(difficulty))
        print("See you next time!")

if __name__ == '__main__':
    sudoku = SudokuGame()
    sudoku.start()
    