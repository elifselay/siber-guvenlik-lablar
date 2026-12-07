import socket
import json

def add(a, b):
    return a + b

ip = "127.0.0.1"
port = 6000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((ip, port))
server.listen(1)
print("Sunucu hazir, istemci bekleniyor...")

conn, addr = server.accept()
data = conn.recv(1024)
request = json.loads(data.decode())

if request["func"] == "add":
    result = add(request["a"], request["b"])
    response = json.dumps({"result": result})
    conn.send(response.encode())

conn.close()
server.close()
