import random
import pandas as pd

# Make a class for the players


class Player:

    def __init__(self, name, dice_sides):
        self.name = name
        self.dice_sides = dice_sides
        self.score = 0

    def roll_dice(self):
        return random.randint(1, self.dice_sides)

# Make a class to log game data


class LogAnalyzer:

    def __init__(self):
        self.data = []
        self.df = pd.DataFrame()

    def log_round(self, round_number, players, winners):
        round_info = {"Round": round_number}
        for player in players:
            round_info[f"{player.name}_roll"] = player.last_roll
            round_info[f"{player.name}_score"] = player.score
        round_info["Winners"] = ", ".join([w.name for w in winners])
        self.data.append(round_info)

    def to_dataframe(self):
        self.df = pd.DataFrame(self.data)
        return self.df

    def save_results(self, filename="results.txt"):
        with open(filename, "w") as f:
            for entry in self.data:
                line = f"Round {entry['Round']}: "
                rolls = [f"{col.split('_')[0]} rolled {entry[col]}"
                         for col in entry if "_roll" in col]
                f.write(line + ", ".join(rolls) + "\n")
        print(f"\nResults saved to '{filename}'!")

# Make a class for the game


class Game:

    def __init__(self):
        print("Welcome to Battle of Dices!")
        self.players = []
        self.log = LogAnalyzer()
        self.round_number = 1

    def setup_players(self):
        num_players = int(input("How many players? (2 or more): "))
        for i in range(num_players):
            name = input(f"Enter name for Player {i + 1}: ")
            sides = int(input(f"How many sides for {name}'s dice? "))
            self.players.append(Player(name, sides))

    def play_round(self):
        input(f"\nRound {self.round_number}: Press ENTER to roll the dice...")

        # Roll dice
        for player in self.players:
            player.last_roll = player.roll_dice()
            print(f"{player.name} rolled: {player.last_roll}")

        # Find winners
        max_roll = max(p.last_roll for p in self.players)
        winners = [p for p in self.players if p.last_roll == max_roll]

        # Update scores
        for w in winners:
            w.score += 1

        # Display results
        if len(winners) == 1:
            print(f"{winners[0].name} wins this round!")
        else:
            print("It's a tie! Winners:", ", ".join([w.name for w in winners]))

        # Log the round
        self.log.log_round(self.round_number, self.players, winners)
        self.round_number += 1

    def play_game(self):
        """Play the game until someone wins 3 times."""
        self.setup_players()
        while max(p.score for p in self.players) < 3:
            self.play_round()

        # Announce champion
        winner = max(self.players, key=lambda p: p.score)
        print(f"\n🏆 {winner.name} is the Battle of Dices Champion! 🏆")

        # Show final scores
        print("\nFinal Scores:")
        for p in self.players:
            print(f"{p.name}: {p.score}")

        # Save log
        filename = input(
            "\nEnter filename to save results (default: results.txt): ").strip()
        if not filename:
            filename = "results.txt"
        self.log.save_results(filename)

        # Show DataFrame summary
        print("\n--- Game Summary ---")
        df = self.log.to_dataframe()
        print(df)


# Run the game
if __name__ == "__main__":
    game = Game()
    game.play_game()
