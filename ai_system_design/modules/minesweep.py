import json
from enum import IntEnum
from dataclasses import dataclass
from uuid import uuid1
import time
from random import randint

class MoveType(IntEnum):
    EXPANSION = 1
    FLAG = 2

class CellType(IntEnum):
    UNKNOWN = 0
    KNOWN = 1

@dataclass(frozen=True)
class Cell:
    value: int
    row: int
    column: int

@dataclass(frozen=True)
class Move:
    move_type: MoveType
    row: int
    column: int

@dataclass(frozen=True)
class BoardConfig:
    rows: int
    columns: int
    mines: int

DB_PATH = "ai_system_design/modules/minesweep.json"

DIFFICULTY_XP = [300, 600, 1000]
DIFFICULTY_CONFIG = [
    BoardConfig(rows=10, columns=10, mines=10),
    BoardConfig(rows=16, columns=16, mines=40),
    BoardConfig(rows=16, columns=30, mines=99),
]

class Difficulty(IntEnum):
    EASY = 1
    HARD = 2
    EXPERT = 3

def seconds_to_minutes_str(t: float):
    minutes = int(t // 60)
    seconds = int(t - 60 * minutes)
    return f"{minutes}:{seconds}"

class MineSweepDB:
    def __init__(self, db_path: str = DB_PATH) -> None:
        self.db_path = db_path

    def get_db(self):
        return json.load(open(self.db_path))

    def make_progress(self, t: int, difficulty: str, xp: int) -> dict[str, str | int]:
        return {
            "difficulty": difficulty,
            "time": t, 
            "experience": xp
        }

    def get_player_info(self) -> dict[str, str | int]:
        data = self.get_db()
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

    def save_player_progress(self, progress: dict[str, str | int]) -> None:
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


class MineSweepEngine:
    def __init__(self, board_config: BoardConfig = BoardConfig(rows=10, columns=10, mines=10)) -> None:
        self.cells = [[0 for _ in range(board_config.columns)] for _ in range(board_config.rows)]
        self.board_config = board_config

    def is_solved(self) -> bool:
        for row in self.cells:
            for v in row:
                if v == 0:
                    return False
        return True

    def make_move(self, move: Move) -> bool:
            if not self.is_mine(move) and CellType(self.cells[move.row][move.column]) == CellType.UNKNOWN:
                return True
            else: return False

    def is_mine(self, move: Move) -> bool:
        #TODO Logic
        return True

    def generate_board(self) -> None:
        i = 0
        while i < self.board_config.mines:
            self.cells[randint(0, self.board_config.rows - 1)][randint(0, self.board_config.columns - 1)] = 9
            i += 1

        for i in range(self.board_config.rows):
            for j in range(self.board_config.columns):
                if self.cells[i][j] != 9:
                    self.cells[i][j] = self.count_mines(Cell(self.cells[i][j], i, j))

    def count_mines(self, cell: Cell) -> int:
        count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if 0 <= i + cell.row < self.board_config.rows and 0 <= j + cell.column < self.board_config.columns:
                    if self.cells[i + cell.row][j + cell.column] == 9:
                        count += 1
        return count
    

class MineSweep:
    def __init__(self, db_path: str = DB_PATH) -> None:
        self.db = MineSweepDB(db_path)

    def play(self, difficulty: Difficulty) -> None:
        self.make_board()
        self.display_board()
        start = time.time()
        while not self.engine.is_solved():
            print(f"Enter a 1 to expand or 2 to place a flag in the position (row, column) like this 'move_type row column' to apply the move to the wanted position.")
            choice = input(f"Move (i.e. 1 0 0): ").split()
            if len(choice) != 3:
                print("Please enter a valid move.")
                continue
            self.display_board()
            print(f"Timer: {seconds_to_minutes_str(time.time() - start)}")
            move = Move(MoveType(choice[0]), int(choice[1]), int(choice [2]))
            if self.engine.make_move(move):
                print(f'Added {move.move_type.name} to the ({move.row}, {move.column}) position successfully.')
            else:
                print(f'Error adding {move.move_type.name} to the ({move.row}, {move.column}) position because it is not valid.')
        game_time = time.time() - start   
        progress = self.db.make_progress(int(game_time), difficulty.name.lower(), DIFFICULTY_XP[difficulty.value - 1])
        self.db.save_player_progress(progress)
        print(f"Congratulations on solving the {difficulty.name.lower().capitalize()} puzzle!")
        print(f"You have made it in {seconds_to_minutes_str(game_time)} minutes and earned {DIFFICULTY_XP[difficulty.value - 1]} experience points!") 
    
    def make_board(self) -> None:
        self.engine.generate_board()

    def display_board(self) -> None:
        print(f"\nMinesweep board #{uuid1()}")
        for i, row in enumerate(self.engine.cells):
            print(f"{'----' * len(row)}")
            print(end="| ")
            for j, column_value in enumerate(row):
                if column_value != 9:
                    print(f"{column_value if column_value else ' '}", end=" | ")
                else:
                    print(f"{'M'}", end=" | ")
            print()
        print(f"{'----' * len(self.engine.cells)}")
        print("Mines left: {}".format(self.count_mines_left()))

    def count_mines_left(self) -> int:
        count = 0
        #TODO Logic  
        return count

    def start(self):
        print(f"Welcome to MineSweep, {str(self.db.get_player_info()["name"]).split()[0]}! Your current level is: {self.db.get_player_info()["level"]}.")
        choice = ""
        while choice != "quit":
            choice = input("Enter quit to 'quit' the game, 'stats' to show the statistics, or 'play' to play the game: ")
            match choice:
                case "stats": 
                    self.show_stats()
                case "play":
                    print("To start playing choose a difficulty:")
                    difficulty = int(input("1. Easy (300 xp) - 2. Hard (600 xp) - 3. Expert (1000 xp): "))
                    self.engine = MineSweepEngine(DIFFICULTY_CONFIG[Difficulty(difficulty).value - 1])
                    self.play(Difficulty(difficulty))
        print("See you next time!")

    def show_stats(self) -> None:
        data = self.db.get_db()
        for k, v in data.items():
            if "time" in k: v = seconds_to_minutes_str(v)
            if isinstance(v, dict):
                print(k)
                for k_, v_ in v.items():
                    if "time" in k_: v_ = seconds_to_minutes_str(v_)
                    print('\t', k_.capitalize(), v_, sep=": ")
            else:
                print(k.capitalize(), v, sep=": ")


if __name__ == '__main__':
    minesweep = MineSweep()
    minesweep.start()