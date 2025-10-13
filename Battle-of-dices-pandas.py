import random
import pandas as pd


def rollDice(sides):
    """Roll a dice with the given number of sides."""
    return random.randint(1, sides)


print("Welcome to Battle of Dices!")


class LogAnalyzer:
    def __init__(self, player_names=None):
        self.data = []
        self.player_names = player_names if player_names else []
        self.df = pd.DataFrame()
        self.save_filename = None  # store filename for saving

    def log_round(self, round_number, rolls, player_wins, winners):
        round_info = {"Round": round_number}
        for i, name in enumerate(self.player_names):
            round_info[f"{name}_roll"] = rolls[i]
            round_info[f"{name}_score"] = player_wins[i]
        round_info["Winners"] = ", ".join(
            [self.player_names[w] for w in winners]
        )
        self.data.append(round_info)

    def to_dataframe(self):
        self.df = pd.DataFrame(self.data)
        return self.df

    def show(self):
        if self.df.empty:
            self.to_dataframe()
        print("\n--- Game DataFrame ---")
        print(self.df)

    def load_from_file(self, filename):
        """Load previous dice battle logs from a text file."""
        try:
            with open(filename, "r") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print(f"File '{filename}' not found.")
            return

        for line in lines:
            try:
                _, rolls_part = line.strip().split(":", 1)
            except ValueError:
                continue  # skip malformed lines

            rolls_dict = {}
            for part in rolls_part.split(","):
                part = part.strip()
                if " rolled " in part:
                    name, _, roll = part.partition(" rolled ")
                    try:
                        rolls_dict[name] = int(roll)
                    except ValueError:
                        continue  # skip invalid rolls
                    if name not in self.player_names:
                        self.player_names.append(name)

            self.data.append(rolls_dict)

        self.df = pd.DataFrame(self.data, columns=self.player_names)
        self.df.index += 1
        self.df.index.name = "Round"
        print("\nLog file loaded successfully!")
        print(self.df)

    def save_to_file(self):
        """Save the game log to the chosen file."""
        if not self.save_filename:
            self.save_filename = input(
                "Enter filename to save the log (e.g., results.txt): ")

        with open(self.save_filename, "w") as f:
            for entry in self.data:
                round_info = f"Round {entry['Round']}: "
                rolls_info = ", ".join(
                    [f"{name} rolled {entry[f'{name}_roll']
                                      }" for name in self.player_names]
                )
                winners = entry["Winners"]
                f.write(f"{round_info}{rolls_info} | Winners: {winners}\n")

        print(f"\n✅ Game log saved to '{self.save_filename}'")


# Ask for number of players
num_players = int(input("How many players? (2 or more): "))

# Ask for nicknames
player_names = []
for i in range(num_players):
    name = input(f"Enter nickname for Player {i + 1}: ")
    player_names.append(name)

player_wins = [0] * num_players
round_number = 1

# Ask for dice sides for each player
dice_sides = []
for i in range(num_players):
    sides = int(input(f"How many sides for {player_names[i]}'s dice? "))
    dice_sides.append(sides)

# Create LogAnalyzer instance
log = LogAnalyzer(player_names)

# Ask if user wants to load a previous log
load_choice = input(
    "Do you want to load a previous log file? (y/n): ").strip().lower()
if load_choice == "y":
    filename = input("Enter log file name: ")
    log.load_from_file(filename)

# Ask once what file to save the game results in
log.save_filename = input(
    "Enter filename where results should be saved (e.g., results.txt): ")

# Play until someone wins 3 times
while max(player_wins) < 3:
    input(f"\nRound {round_number}: Press ENTER to roll the dice...")

    rolls = []
    for i in range(num_players):
        roll = rollDice(dice_sides[i])
        rolls.append(roll)
        print(f"{player_names[i]} rolled: {roll}")

    max_roll = max(rolls)
    winners = [i for i, r in enumerate(rolls) if r == max_roll]

    # Give a point to all players with the highest roll
    for w in winners:
        player_wins[w] += 1

    # Log the round
    log.log_round(round_number, rolls, player_wins, winners)

    if len(winners) == 1:
        print(f"{player_names[winners[0]]} wins this round!")
    else:
        print("It's a tie! The following players get a point:",
              ", ".join([player_names[w] for w in winners]))

    # Show current score
    print("Score:", " | ".join(
        [f"{player_names[i]} = {w}" for i, w in enumerate(player_wins)]))
    round_number += 1

# Announce the overall winner
winner = player_wins.index(max(player_wins))
print(f"\n🏆 {player_names[winner]} is the newest Battle of Dices Champion!! 🏆")

# Show DataFrame
log.show()

# Automatically save the results
log.save_to_file()

print("Thanks for playing Battle of Dices!")
