import socket
import threading
data = 16
format = 'utf-8'
server_port = 5050
hostname = socket.gethostname()
client_ip = socket.gethostbyname(hostname)
server_ip = client_ip
server_socket_address = (server_ip, server_port)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(server_socket_address)
server.listen(1)
print("Server is listening now.....")

def client_handler(server_sock, client_addr):
    print(f"Connection from client established.", client_addr)
    connected = True
    while connected:
        length_upcoming = server_sock.recv(data).decode(format)
        print(f"Length of upcoming message: {length_upcoming}")
        if length_upcoming:
            message = server_sock.recv(int(length_upcoming)).decode(format)

            if message == "disconnect":
                connected = False
                print("Connection closed by client.", client_addr)
                server_sock.send("BYEEEEEEEEE".encode(format))
            else:
                print(f"Message from client: {message}")
                vowels = "aeiouAEIOU"
                counter = 0
                for i in message:
                    if i in vowels:
                        counter += 1
                if counter == 0:
                    reply = "Not enough vowels"
                elif counter <= 2:
                    reply = "Enough vowels I guess"
                else:
                    reply = "Too many vowels"
                server_sock.send(reply.encode(format))

    server_sock.close()

while True:
    server_sock, client_addr = server.accept()
    print(f"Connection from client established.", client_addr)
    thread = threading.Thread(target=client_handler, args=(server_sock, client_addr))
    thread.start()