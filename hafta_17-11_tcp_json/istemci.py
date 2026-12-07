import socket
import json

ip = "127.0.0.1"
port = 6000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((ip, port))

request = json.dumps({"func": "add", "a": 5, "b": 7})
client.send(request.encode())

data = client.recv(1024)
response = json.loads(data.decode())
print("Gelen cevap:", response)

client.close()
