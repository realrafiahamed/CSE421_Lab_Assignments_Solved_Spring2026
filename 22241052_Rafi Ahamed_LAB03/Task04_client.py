import socket
HEADER = 16
ENCODING = 'utf-8'
PORT = 5050
host_name = socket.gethostname()
server_ip = socket.gethostbyname(host_name)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((server_ip, PORT))

def send_data(text):
    encoded_text = text.encode(ENCODING)
    msg_len = len(encoded_text)
    len_info = str(msg_len).encode(ENCODING)
    len_info += b' ' * (HEADER - len(len_info))
    client_socket.send(len_info)
    client_socket.send(encoded_text)
    server_reply = client_socket.recv(128).decode(ENCODING)
    print("Server says:", server_reply)

while True:
    user_input = input("Input number of hours worked: ")
    send_data(user_input)
    if user_input == "disconnect":
        break