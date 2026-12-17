import random

MIN_NUMBER = 0
MAX_NUMBER = 500


class GuessGame:
    def __init__(self):
        self.secret = None
        self.attempts = 0
        self.best = None
        self.round = 0

    def start_round(self):
        self.secret = random.randint(MIN_NUMBER, MAX_NUMBER)
        self.attempts = 0
        self.round += 1

    def guess(self, number):
        self.attempts += 1
        if number < self.secret:
            return "TOO_LOW"
        if number > self.secret:
            return "TOO_HIGH"

        if self.best is None or self.attempts < self.best:
            self.best = self.attempts
        self.secret = None
        return f"CORRECT {self.attempts} {self.best}"


def handle_message(game, line):
    parts = line.strip().split()
    if len(parts) == 0:
        return "ERROR Unknown command"

    command = parts[0].upper()

    if command == "START" and len(parts) == 1:
        game.start_round()
        return f"OK {game.round}"

    if command == "GUESS":
        if game.secret is None:
            return "ERROR No active round, send START first"
        if len(parts) != 2:
            return "ERROR Invalid input"
        try:
            number = int(parts[1])
        except ValueError:
            return "ERROR Invalid input. write a number between 0 and 500"
        if number < MIN_NUMBER or number > MAX_NUMBER:
            return "ERROR Invalid input: number must be between 0 and 500"
        return game.guess(number)

    return "ERROR Unknown command"


def session_summary(game):
    if game.best is None:
        return "Your best score this session: no rounds won"
    return f"Your best score this session: {game.best} attempts"


if __name__ == "__main__":
    game = GuessGame()
    while True:
        line = input("> ")
        if line.strip().upper() == "QUIT":
            print(session_summary(game))
            break
        print(handle_message(game, line))
