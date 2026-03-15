import socket
HOST = "172.26.3.144"
PORT = 10000
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
	s.connect((HOST, PORT))
	s.sendall(b"ola servidor")
	data = s.recv(1024)
print ("recebido:", data.decode())


