import socket

server_address = ("localhost", 1313)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.bind(server_address)
    sock.listen(1)
    print("Sunucu 127.0.0.1:1313 adresinde dinliyor...")

    client, client_address = sock.accept()

    with client:
        print(f"Bağlantı geldi: {client_address[0]}:{client_address[1]}")

        with client.makefile("r", encoding="utf-8") as reader:
            client.sendall("Toplama sunucusuna hoş geldiniz!\n".encode("utf-8"))
            client.sendall("Lütfen birinci sayıyı girin:\n".encode("utf-8"))
            number1 = reader.readline().strip()

            client.sendall("Lütfen ikinci sayıyı girin:\n".encode("utf-8"))
            number2 = reader.readline().strip()

            try:
                total = int(number1) + int(number2)
            except ValueError:
                client.sendall("Lütfen geçerli tamsayılar girin.\n".encode("utf-8"))
            else:
                print(f"Gelen sayılar: {number1} and {number2} = {total}")
                reply = f"{number1} + {number2} = {total}\n"
                client.sendall(reply.encode("utf-8"))

print("İstemci bağlantısı kapandı.")
