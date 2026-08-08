import socket
data = 16
format = 'utf-8'
server_port = 5050
hostname = socket.gethostname()
client_ip = socket.gethostbyname(hostname)
server_ip = client_ip
server_socket_address = (server_ip, server_port)
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(server_socket_address)

def send_msg(msg):
    message = msg.encode(format)
    message_length = len(message)
    message_length_str = str(message_length).encode(format)
    message_length_str += b' ' * (data - len(message_length_str))
    client.send(message_length_str)
    client.send(message)
    sent_by_server = client.recv(128).decode(format)
    print(sent_by_server)

while True:
    msg = input("Enter a message to send to the server: ")
    send_msg(msg)
    if msg == "disconnect":
        break