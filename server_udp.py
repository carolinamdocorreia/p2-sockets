import socket
HOST = ""
PORT = 10000
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
print("servidor UDP a escuta no porto", PORT)
while True:
	data, addr = sock.recvfrom(4096)
	if not data:
		continue
	resposta = (b"servidor UDP: " + data)
	sock.sendto(resposta, addr)

