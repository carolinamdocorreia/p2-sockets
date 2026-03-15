import socket
import sys
import select
PORT = 10000
BUFF = 4096
def run_server():
	sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
	sock.bind(("", PORT))
	print("servidor UDP a escuta no porto", PORT, "...")
	peer = None
	inputs = [sys.stdin, sock]
	running = True
	while running:
		readable, _, _ = select.select(inputs, [], [])
		for r in readable:
			if r is sock:
				data, addr = sock.recvfrom(BUFF)
				if peer is None:
					peer = addr
					print("conversa 1-a-1 iniciada com", peer)
					if addr == peer:
						try:
							print("<<", data.decode("utf-8", errors="ignore"), end = "")
						except Exception:
							print("<<[bytes recebidos]")
			else:
				pass
		else:
			line = sys.stdin.readline()
			if not line:
				running = False
				break
			if peer is not None:
				sock.sendto(line.encode("utf-8"), peer)
			else:
				print("(aguardando que um cliente fale primeiro para fixar a conversa.)")
def run_client(ip):
	sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
	server = (ip, PORT)
	print("cliente UDP pronto, escreve e carrega enter. ctrl+c ou ctrl+d para sair.")
	sock.sendto(b"[client entrou]\n, server")
	inputs = [sys.stdin, sock]
	running = True
	while running:
		readable, _, _ = select.select(inputs, [], [])
		for r in readable:
			if r is sock:
				data, addr = sock.recvfrom(BUFF)
				try:
					print("<<", data.decode("utf-8", errors="ignore"), end = "")
				except Exception:
					print("<<[bytes recebidos]")
				else:
					line = sys.stdin.readline()
					if not line:
						running = False
						break
					sock.sendto(line.encode("utf-8"), server)
def main():
	if len(sys.argv) == 1:
		run_server()
	elif len(sys.argv) == 2:
		run_client(sys.argv[1])
	else:
		print("uso:")
		print("python3 chat_udp.py")
		print("python3 chat_udp.py 172.26.3.144")
		sys.exit(1)
if __name__ == "__main__":
	try:
		main()
	except KeyboardInterrupt:
		print("\nInterrompido pelo utilizador.")

