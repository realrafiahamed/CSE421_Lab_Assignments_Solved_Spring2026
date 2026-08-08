import socket
HEADER = 16
ENCODING = 'utf-8'
PORT = 5050
host = socket.gethostname()
server_ip = socket.gethostbyname(host)
address = (server_ip, PORT)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(address)
server_socket.listen(1)
print("Server started. Waiting for clients...")

while True:
    conn, addr = server_socket.accept()
    print("Client connected:", addr)
    running = True
    while running:
        incoming_length = conn.recv(HEADER).decode(ENCODING)
        print("Upcoming message length:", incoming_length)

        if incoming_length:
            text = conn.recv(int(incoming_length)).decode(ENCODING)

            if text == "disconnect":
                running = False
                print("Client disconnected:", addr)
                conn.send("Goodbye".encode(ENCODING))
            else:
                print("Received from client:", text)

                vowel_set = "aeiouAEIOU"
                count = 0
                for ch in text:
                    if ch in vowel_set:
                        count += 1
                if count == 0:
                    response = "Not enough vowels"
                elif count <= 2:
                    response = "Enough vowels I guess"
                else:
                    response = "Too many vowels"
                conn.send(response.encode(ENCODING))
    conn.close()