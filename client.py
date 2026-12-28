import socket

server_address = ("localhost", 1313)
print(f"Connecting to {server_address[0]}:{server_address[1]}")

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect(server_address)
        print("Connected to the server.")

        with sock.makefile("r", encoding="utf-8") as reader:
            print(reader.readline().rstrip())  # Server greeting

            for _ in range(2):
                print(reader.readline().rstrip())  # Number prompt

                while True:
                    try:
                        number = int(input())
                        break
                    except ValueError:
                        print("Please enter an integer.")

                sock.sendall(f"{number}\n".encode("utf-8"))

            print(f"Server: {reader.readline().rstrip()}")

except ConnectionRefusedError:
    print("Could not connect to the server.")
    raise SystemExit(1)

print("Connection closed.")
