import socket

server_address = ("localhost", 1313)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.bind(server_address)
    sock.listen(1)
    print("Waiting for a client to connect")

    client, client_address = sock.accept()

    with client:
        print(f"Connection from client {client_address[0]}:{client_address[1]}")

        with client.makefile("r", encoding="utf-8") as reader:
            client.sendall("Addition operations\n".encode("utf-8"))
            client.sendall("Choose first number:\n".encode("utf-8"))
            number1 = reader.readline().strip()

            client.sendall("Choose second number:\n".encode("utf-8"))
            number2 = reader.readline().strip()

            try:
                total = int(number1) + int(number2)
            except ValueError:
                client.sendall("Please enter valid integers.\n".encode("utf-8"))
            else:
                print(f"Numbers: {number1} and {number2} = {total}")
                reply = f"{number1} + {number2} = {total}\n"
                client.sendall(reply.encode("utf-8"))

print("Client connection closed")
