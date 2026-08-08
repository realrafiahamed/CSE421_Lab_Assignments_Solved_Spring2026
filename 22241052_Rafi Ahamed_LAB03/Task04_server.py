import socket
HEADER_SIZE = 16
ENC = 'utf-8'
PORT_NO = 5050
host = socket.gethostname()
server_ip = socket.gethostbyname(host)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((server_ip, PORT_NO))
server_socket.listen()
print("Server is listening...")

while True:
    conn, addr = server_socket.accept()
    print("Client connected:", addr)
    connected = True
    while connected:
        msg_length = conn.recv(HEADER_SIZE).decode(ENC)
        if msg_length:
            message = conn.recv(int(msg_length)).decode(ENC)
            if message == "disconnect":
                connected = False
                conn.send("Connection closed".encode(ENC))
            else:
                hours = int(message)
                if hours <= 40:
                    salary = hours * 200
                else:
                    salary = 8000 + (hours - 40) * 300
                conn.send(f"Salary: Tk {salary}".encode(ENC))
    conn.close()