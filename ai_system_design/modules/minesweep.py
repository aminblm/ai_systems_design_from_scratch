import json
from enum import IntEnum
from dataclasses import dataclass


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

class MineSweepEngine:
    def __init__(self, board_config: BoardConfig = BoardConfig(rows=10, columns=10, mines=10)) -> None:
        self.cells = [[0 for _ in range(board_config.columns)] for _ in range(board_config.rows)]


class MineSweep:
    def __init__(self, board_config: BoardConfig = BoardConfig(rows=10, columns=10, mines=10), db_path: str = DB_PATH) -> None:
        self.engine = MineSweepEngine(board_config)
        self.db = MineSweepDB(db_path)
        
    def start(self):
        print(f"Welcome to Sudoku, {str(self.db.get_player_info()["name"]).split()[0]}! Your current level is: {self.db.get_player_info()["level"]}.")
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
    minesweep = MineSweep()
    minesweep.start()