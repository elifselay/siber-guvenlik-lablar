import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
veri = b"A" * 4000
sock.sendto(veri, ("127.0.0.1", 5000))
print(len(veri), "bayt gonderildi")
sock.close()
