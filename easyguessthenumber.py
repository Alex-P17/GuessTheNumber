import random

MIN_NUMBER = 0
MAX_NUMBER = 500


class GuessGame:
    #date pt runda curenta
    def __init__(self):
        self.secret = None   
        self.attempts = 0   
        self.best = None     

    def start_round(self):
        self.secret = random.randint(MIN_NUMBER, MAX_NUMBER)
        self.attempts = 0

    def guess(self, number):
        self.attempts += 1

        if number < self.secret:
            return "TOO_LOW"
        if number > self.secret:
            return "TOO_HIGH"

        
        if self.best is None or self.attempts < self.best:
            self.best = self.attempts

        attempts = self.attempts
        self.secret = None   # runda terminata
        return f"CORRECT {attempts} {self.best}"


def handle_message(game, line):
    
    parts = line.strip().split()

    if len(parts) == 1 and parts[0] == "START":
        game.start_round()
        return "OK"

    if len(parts) == 2 and parts[0] == "GUESS":
        
        if game.secret is None:
            return "ERROR Invalid input"

        
        try:
            number = int(parts[1])
        except ValueError:
            return "ERROR Invalid input"

        
        if number < MIN_NUMBER or number > MAX_NUMBER:
            return "ERROR Invalid input"

        return game.guess(number)

    
    return "ERROR Invalid input"



if __name__ == "__main__":
    game = GuessGame()
    print("Comenzi: START, GUESS <numar>, QUIT")
    while True:
        line = input("> ")
        if line.strip() == "QUIT":
            break
        print(handle_message(game, line))
