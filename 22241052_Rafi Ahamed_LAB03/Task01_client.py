import socket
HEADER = 16
ENCODING = 'utf-8'
PORT = 5050
host_name = socket.gethostname()
client_address = socket.gethostbyname(host_name)
server_address = (client_address, PORT)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(server_address)

def send_message(text):
    encoded_msg = text.encode(ENCODING)
    msg_length = len(encoded_msg)
    length_info = str(msg_length).encode(ENCODING)
    length_info += b' ' * (HEADER - len(length_info))
    client_socket.send(length_info)
    client_socket.send(encoded_msg)
    reply = client_socket.recv(128).decode(ENCODING)
    print("Server replied:", reply)

send_message(f"Client host: {host_name}, Client IP: {client_address}")
send_message("disconnect")