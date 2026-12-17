import socket

from guessthenumber import GuessGame, handle_message, session_summary

HOST = "127.0.0.1"
PORT = 5000


def handle_client(conn, addr):
    
    print(f"Client connected: {addr}")
    game = GuessGame()   

    
    reader = conn.makefile("r", encoding="utf-8", errors="replace")
    for line in reader:          
        line = line.strip()
        if line == "":
            continue

        print(f"{addr} -> {line}")

        if line.upper() == "QUIT":
            summary = session_summary(game)
            print(f"{addr} <- {summary}")
            conn.sendall((summary + "\n").encode("utf-8"))
            break

        response = handle_message(game, line)
        print(f"{addr} <- {response}")

        conn.sendall((response + "\n").encode("utf-8"))

    reader.close()
    print(f"Client disconnected: {addr}")


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    
    server.settimeout(1.0)
    print(f"Server listening on {HOST}:{PORT}")

    try:
        while True:
            try:
                conn, addr = server.accept()
            except socket.timeout:
                continue     

            conn.settimeout(None)   
            with conn:
                try:
                    handle_client(conn, addr)
                except ConnectionResetError:
                    print(f"Connection with {addr} was reset.")
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
