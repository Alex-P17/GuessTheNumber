import socket

from easyguessthenumber import GuessGame, handle_message

HOST = "127.0.0.1"
PORT = 5000


def handle_client(conn, addr):
    
    print(f"Client conectat: {addr}")
    game = GuessGame()   

    
    reader = conn.makefile("r", encoding="utf-8")
    for line in reader:          
        line = line.strip()
        if line == "":
            continue

        print(f"{addr} -> {line}")
        response = handle_message(game, line)
        print(f"{addr} <- {response}")

        conn.sendall((response + "\n").encode("utf-8"))

    reader.close()
    print(f"Client deconectat: {addr}")


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    
    server.settimeout(1.0)
    print(f"Serverul asculta pe {HOST}:{PORT} (Ctrl+C ca sa-l opresti)")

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
                    print(f"Conexiunea cu {addr} s-a intrerupt brusc")
    except KeyboardInterrupt:
        print("\nServer oprit.")
    finally:
        server.close()


if __name__ == "__main__":
    main()
