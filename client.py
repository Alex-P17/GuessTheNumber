import socket

HOST = "127.0.0.1"
PORT = 5000


def send_message(sock, reader, message):
    sock.sendall((message + "\n").encode("utf-8"))
    return reader.readline().strip()


def start_round(sock, reader):
    response = send_message(sock, reader, "START")
    print(f"Round {response.split()[1]} started!")


def show_response(response):
    parts = response.split()

    if response == "TOO_LOW":
        print("The number is higher.")
    elif response == "TOO_HIGH":
        print("The number is lower.")
    elif parts[0] == "CORRECT":
        print(f"Correct! You found it in {parts[1]} attempts. Best: {parts[2]} attempts.")
        return True
    elif parts[0] == "ERROR":
        print("Warning: " + response[len("ERROR "):])

    return False


def main():
    sock = socket.create_connection((HOST, PORT))
    reader = sock.makefile("r", encoding="utf-8")

    print("Guess a number between 0 and 500. Type quit to exit.")

    command = input("Type start to begin: ").strip().lower()
    while command not in ("start", "quit"):
        command = input("Type start to begin: ").strip().lower()

    if command == "start":
        start_round(sock, reader)

    while command == "start":
        guess = input("Your guess: ").strip()
        if guess.lower() == "quit":
            break

        response = send_message(sock, reader, f"GUESS {guess}")
        if show_response(response):
            answer = input("Play again? (y/n) ").strip().lower()
            if answer != "y":
                break
            start_round(sock, reader)

    print(send_message(sock, reader, "QUIT"))
    reader.close()
    sock.close()


if __name__ == "__main__":
    main()
