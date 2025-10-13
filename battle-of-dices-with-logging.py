# battle_of_dices_with_logging.py

import os
import random
import pandas as pd

def rollD6():
    return random.randint(1, 6)


class LogAnalyser:
    def __init__(self):
        self.data = []
        self.player_names = []
        self.df = pd.DataFrame()

    def load_logs(self, filename: str) -> pd.DataFrame:
        with open(filename, "r") as f:
            lines = f.readlines()

        for line in lines:
            try:
                round_part, rolls_part = line.strip().split(":", 1)
            except ValueError:
                continue  

            rolls_dict = {}
            for part in rolls_part.split(","):
                part = part.strip()  
                if " rolled " in part:
                    name, _, roll = part.partition(" rolled ")
                    rolls_dict[name] = int(roll)
                    if name not in self.player_names:
                        self.player_names.append(name)

            self.data.append(rolls_dict)

        self.df = pd.DataFrame(self.data, columns=self.player_names)
        self.df.index += 1  
        self.df.index.name = "Round"
        return self.df


def play_battle_of_dices():
    print("🎲 Welcome to Battle of Dices! 🎲")
    print("Rules: Each player rolls a D6. First to 3 round wins is the champion.")

    player1_wins = 0
    player2_wins = 0
    rounds_played = 0

    round_numbers = []
    p1_rolls = []
    p2_rolls = []

    # Gameloop
    while player1_wins < 3 and player2_wins < 3:
        input("\nPress ENTER to roll the dice...")

        p1 = rollD6()
        p2 = rollD6()
        print(f"Player 1 rolled: {p1}")
        print(f"Player 2 rolled: {p2}")

        if p1 > p2:
            player1_wins += 1
            print("Player 1 wins this round!")
        elif p1 < p2:
            player2_wins += 1
            print("Player 2 wins this round!")
        else:
            print("It's a tie! No one gets a round win.")

        rounds_played += 1
        print(f"Score: Player 1 {player1_wins} – {player2_wins} Player 2")

        round_numbers.append(rounds_played)
        p1_rolls.append(p1)
        p2_rolls.append(p2)

        if player1_wins < 3 and player2_wins < 3:
            input("Press ENTER to continue...")

    champ = "Player 1" if player1_wins == 3 else "Player 2"
    print(f"\n🏆 {champ} is the newest Battle of Dices Champion! It took {rounds_played} rounds.")

    filename = input("\nEnter a filename to save the log (e.g. results.log): ").strip()
    if not filename:
        filename = "battle_summary.log"
    elif "." not in filename:
        filename += ".log"

    folder = os.path.dirname(filename)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(filename, "w", encoding="utf-8") as f:
        for i in range(len(round_numbers)):
            f.write(
                f"Round {round_numbers[i]}: "
                f"Player 1 rolled {p1_rolls[i]}, "
                f"Player 2 rolled {p2_rolls[i]}\n"
            )
    print(f"📝 Log saved to '{filename}'")

    return filename


if __name__ == "__main__":
    log_file = play_battle_of_dices()

    analyser = LogAnalyser()
    df = analyser.load_logs(log_file)

    print("\nDataFrame (rounds as rows, players as columns):")
    print(df)

    print("\nBasic stats per player:")

    print("Mean rolls:")
    print(df.mean(numeric_only=True))
    print("Max rolls:")
    print(df.max(numeric_only=True))
