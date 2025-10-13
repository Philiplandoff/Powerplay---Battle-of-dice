import random
import pandas as pd
print("🎲 Welcome to Battle of Dices! 🎲")

class Dice:
    def rollD6(self):
        return random.randint(1, 6)
    def rollD10(self):
        return random.randint(1, 10)
    
# DataFrame
class LogAnalyser:
    def __init__(self, filename):
        self.data = []
        self.player_names = []
        self.df = pd.DataFrame()
        if filename:
            self.load_log(filename)

    def load_log(self, filename):
        with open(filename, "r") as f:
            lines = f.readlines()
        for line in lines:
            if not line.startswith("Round"):
                continue
            try:
                _, rolls_part = line.split(":", 1)
            except ValueError:
                continue

            rolls_dict = {}
            for part in rolls_part.split(","):
                part = part.strip()
                if "rolled" in part:
                    name, _, roll = part.partition("rolled")
                    name = name.strip()
                    roll = roll.strip()
                    try:
                        roll_value = int(roll)
                    except ValueError:
                        continue
                    rolls_dict[name] = roll_value
                    if name not in self.player_names:
                        self.player_names.append(name)
            if rolls_dict:
                self.data.append(rolls_dict)

        self.df = pd.DataFrame(self.data, columns=self.player_names)
        self.df.index += 1
        self.df.index.name = "Round"



dice = Dice()
rounds = 0

winning_score = 3
player_names = []
player_wins = []


number_of_players = int(input("how many players?"))


for i in range(number_of_players):
    name = input(f"what is the name of player {i + 1}?")
    player_names.append(name)


for i in range(number_of_players):
    player_wins.append(0)


player_rolls_history = [] 
for i in range(number_of_players):
    player_rolls_history.append([])

gameover = False
# Game Loop
while gameover is False:
    print(f"Round {rounds+1}:")

    current_rolls = []

    for i in range(number_of_players):
        roll1 = dice.rollD6()
        roll2 = dice.rollD10()
        total_rolls = roll1 + roll2
        current_rolls.append(total_rolls)
        player_rolls_history[i].append(total_rolls) 
        print(f"{player_names[i]} rolled a {roll1} and {roll2}, the total is {total_rolls}")

    max_roll = max(current_rolls)

    winners = []

    for j in range(len(current_rolls)):
        if current_rolls[j] == max_roll:
            winners.append(player_names[j])
            player_wins[j] += 1
    
    print(f"Winners of this round are: {winners} with a roll of {max_roll}")
    for z in range(number_of_players):
        if player_wins[z] >= winning_score:
            print("\nGame Over!")
            print(f"{player_names[z]} is the new Battle of Dices Champion!")
            gameover = True
    if gameover is False:
        print("Current scores:")
        for k in range(number_of_players):
            print(f"{player_names[k]}: {player_wins[k]} wins")
        rounds += 1
        input("\nPress ENTER to continue to the next round...")

print("\nGame Over! Here are the rolls history for each player:")
for i in range(number_of_players):
    print(f"{player_names[i]}'s rolls: {player_rolls_history[i]}")

filename = None
save_history = input("Do you want to save the game history to a file? (yes/no): ")
if save_history == "yes":
    filename = input("Enter the filename to save the history: ")
    with open(filename, "w") as file:
        for round_number in range(rounds):
            rolls_str = ", ".join(
                f"{player_names[i]} rolled {player_rolls_history[i][round_number]}"
                for i in range(number_of_players)
            )
            file.write(f"Round {round_number + 1}: {rolls_str}\n")
    print(f"Game history saved to {filename}")


if filename:
    analyse = LogAnalyser(filename)
    print("\n📊 Game DataFrame:\n")
    print(analyse.df)
else:
    print("No file was saved, so DataFrame cannot be created.")

mylog = LogAnalyser()
mylog.load_bod_file("results.txt")