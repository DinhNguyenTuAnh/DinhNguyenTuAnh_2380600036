
import socket
import ssl
import threading

HOST = 'localhost'
PORT = 12345

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            print("\nTin nhan:", data.decode('utf-8'))
        except:
            break

context = ssl.SSLContext(ssl.PROTOCOL_TLS)
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ssl_socket = context.wrap_socket(
    client_socket,
    server_hostname=HOST
)

ssl_socket.connect((HOST, PORT))

print("Da ket noi SSL Server!")

thread = threading.Thread(
    target=receive_messages,
    args=(ssl_socket,)
)
thread.daemon = True
thread.start()

while True:
    message = input("Nhap tin nhan: ")
    ssl_socket.send(message.encode('utf-8'))
