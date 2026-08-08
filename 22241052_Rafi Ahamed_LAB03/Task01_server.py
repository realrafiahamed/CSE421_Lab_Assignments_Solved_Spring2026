import socket
HEADER = 16
ENCODING = 'utf-8'
PORT = 5050
host_name = socket.gethostname()
server_ip = socket.gethostbyname(host_name)
server_address = (server_ip, PORT)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(server_address)
server_socket.listen(1)
print("Server is running and waiting for connections...")

while True:
    conn, addr = server_socket.accept()
    print("Client connected:", addr)
    active = True
    while active:
        msg_length = conn.recv(HEADER).decode(ENCODING)
        print("Incoming message length:", msg_length)

        if msg_length:
            msg = conn.recv(int(msg_length)).decode(ENCODING)

            if msg == "disconnect":
                active = False
                print("Client disconnected:", addr)
                conn.send("GOODBYE".encode(ENCODING))
            else:
                print("Message from client:", msg)
                conn.send("Server received your message".encode(ENCODING))
    conn.close()