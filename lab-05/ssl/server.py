
import socket
import ssl
import threading

HOST = 'localhost'
PORT = 12345

clients = []

def handle_client(conn):
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = data.decode('utf-8')
            print("Client:", message)

            for client in clients:
                if client != conn:
                    try:
                        client.send(data)
                    except:
                        pass
    except:
        pass
    finally:
        if conn in clients:
            clients.remove(conn)
        conn.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(
    certfile="certificates/server-cert.crt",
    keyfile="certificates/server-key.key"
)

print("SSL Server dang chay...")

while True:
    client_socket, addr = server.accept()

    try:
        ssl_conn = context.wrap_socket(client_socket, server_side=True)
        clients.append(ssl_conn)
        print("Client ket noi:", addr)

        thread = threading.Thread(
            target=handle_client,
            args=(ssl_conn,)
        )
        thread.start()
    except:
        client_socket.close()
