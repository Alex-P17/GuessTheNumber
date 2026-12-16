import socket

HOST = "127.0.0.1"
PORT = 5000


def send_message(sock, reader, message):
    sock.sendall((message + "\n").encode("utf-8"))
    response = reader.readline()
    if response == "":
        raise ConnectionError("Server closed the connection.")
    return response.strip()


def show_response(response):
    
    parts = response.split()

    if response == "TOO_LOW":
        print("The number is higher.")
    elif response == "TOO_HIGH":
        print("The number is lower.")
    elif len(parts) == 3 and parts[0] == "CORRECT":
        attempts = parts[1]
        best = parts[2]
        print(f"Correct! You found it in {attempts} attempts. Best: {best} attempts.")
        return True
    elif parts and parts[0] == "ERROR":
        print("Invalid input. Please enter a whole number between 0 and 500.")
    else:
        print(f"Unexpected response from server: {response}")

    return False


def ask_play_again():
    while True:
        answer = input("Play again? (y/n) ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Please answer with y or n.")


def main():
    try:
        sock = socket.create_connection((HOST, PORT))
    except ConnectionRefusedError:
        print(f"Could not connect to the server at {HOST}:{PORT}. Is server.py running?")
        return

    reader = sock.makefile("r", encoding="utf-8")

    try:
        send_message(sock, reader, "START")
        print("New round started! Guess a number between 0 and 500.")

        while True:
            guess = input("Your guess: ").strip()
            response = send_message(sock, reader, f"GUESS {guess}")
            guessed = show_response(response)

            if guessed:
                if ask_play_again():
                    send_message(sock, reader, "START")
                    print("New round started! Guess a number between 0 and 500.")
                else:
                    print("Goodbye!")
                    break

    except (ConnectionError, ConnectionResetError):
        print("Lost connection to the server.")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
    finally:
        reader.close()
        sock.close()


if __name__ == "__main__":
    main()
