import socket
HOST = ""
PORT = 10000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST,PORT))
s.listen(1)

		print ("servidor TCP espera ligacao...")
		conn, addr = s.accept()
		print ("ligacao estabelecida com: ,addr)

		while True: 


