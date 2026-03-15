import socket
HOST = ""
PORT = 10000
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
	s.bind((HOST, PORT))
	s.listen()
	print("espera de ligacao no porto", PORT)
	conn, addr = s.accept()
	with conn:
		print("ligacao estabelecida com", addr)
		while True:
			data = conn.recv(1024)
			if not data:
				break
			conn.sendall(data)

