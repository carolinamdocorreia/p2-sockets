import socket
import sys
import select
PORT = 10000
BUFF = 4096
def run_server():
	srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
	srv.bind(("", PORT))
	srv.listen(1)
	print("servidor TCP a espera no porto", PORT, "...")
	conn, addr = srv.accept()
	print("ligacao estabelecida com", addr)
	conn.setblocking(False)
	inputs = [sys.stdin, conn]
	running = True
	while running:
		readable, _, _ = select.select(inputs, [], [])
		for r in readable:
			if r is conn:
				data = None
				try:
					data = conn.recv(BUFF)
				except BlockingIOError:
					data = None
				if not data:
					print("peer fechou a ligacao. a sair...")
					running = False
					break
				try:
					print("<<", data.decode("utf-8", errors = "ignore"), end = "")
				except Exception:
					print("<<[bytes recebidos]")
			else:
				line = sys.stdin.readline()
				if not line:
					running = False
					break
				conn.sendall(line.encode("utf-8"))
	conn.close()
	srv.close()
def run_client(ip):
	cli = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	print("a ligar a", ip, PORT, "...")
	cli.connect((ip, PORT))
	cli.setblocking(False)
	print("ligado. escreve e carrega enter. ctrl+c ou ctrl+d para sair.")
	inputs = [sys.stdin, cli]
	running = True
	while running:
		readable, _, _ = select.select(inputs, [], [])
		for r in readable:
			if r is cli:
				data = None
			try:
				data = cli.recv(BUFF)
			except BlockingIOError:
				data = None
			if not data:
				print("\nservidor fechou a ligacao. a sair...")
				running = False
				break
			try:
				print("<<", data.decode("utf-8", errors= "ignore"), end = "")
			except Exception:
				print("<<[bytes recebidos]")
			else:
				line = sys.stdin.readlina()
				if not line:
					running = False
					break
				cli.sendall(line.encode("utf-8"))
	cli.close()
def main():
	if len (sys.argv) == 1:
		run_server()
	elif len (sys.argv) == 2:
		run_client(sys.argv[1])
	else:
		print("uso:")
		print("python3 chat_tcp.py #servidor")
		print("python3 chat_tcp.py 172.26.3.144 #client")
		sys.exit(1)
if __name__ == "__main__":
	try:
		main()
	except KeyboardInterrompt:
		print("\ninterrompido pelo utilizador.")

