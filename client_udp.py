import socket
HOST = "172.26.3.144"
PORT = 10000
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(3.0)
mensagem = "ola via UDP"
sock.sendto(mensagem.encode('utf-8'), (HOST, PORT))
try:
	data, addr = sock.recvfrom(4096)
	print("resposta veio de:", addr)
except socket.timeout:
	print("nao chegou respota (timeout). o servidor esta a correr e na porta certa?")
finally:
	sock.close()


