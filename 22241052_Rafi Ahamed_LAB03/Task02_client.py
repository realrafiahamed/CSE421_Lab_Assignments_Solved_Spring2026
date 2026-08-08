import socket
HEADER = 16
ENCODING = 'utf-8'
PORT = 5050
host_name = socket.gethostname()
client_ip = socket.gethostbyname(host_name)
server_addr = (client_ip, PORT)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(server_addr)

def send_message(text):
    encoded_text = text.encode(ENCODING)
    length = len(encoded_text)
    length_info = str(length).encode(ENCODING)
    length_info += b' ' * (HEADER - len(length_info))
    client_socket.send(length_info)
    client_socket.send(encoded_text)
    response = client_socket.recv(128).decode(ENCODING)
    print("Server response:", response)

while True:
    user_input = input("Type a message for the server: ")
    send_message(user_input)
    if user_input == "disconnect":
        break