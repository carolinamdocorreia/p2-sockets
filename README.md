1. Objetivo de la pratica:
el objetivo principal de esta pratica es comprender el funcionamiento de la comunicacion entre procesos mediante sockets, tanto en TCP como en UDP, y finalmente disenar una aplicacion de chat 1 a 1 capaz de funcionar en modo servidor o modo cliente segun los parametros de ejecucion.

2. Requesitos
python3
netcat
dos maquinas conectadas a la misma red

3. obtener la direccion IP del servidor
ip a

tarea 2: pruebas con netcat:
tcp:
servidor: nc -l 10000
client: nc 172.26.3.144
udp:
servidor: nc -u -l 10000
client: nc -u 172.26.3.144 10000

tarea 5: ejemplos tcp en python
servidor: server_tcp.py
client: client_tcp.py

comportamento observado: 
1. el cliente envia solo un mensaje y termina
2. el servidor acepta una conexion, hace eco del mensaje y finaliza cuado el cliente cierra la conexion
3. el servidor NO acepta una nueva conexion sin reiniciarse

tarea 6: crule entre python y netcat
V servidor python y client en netcat
V servidor netcat y client python

en ambos casos la comunicacion funciona siempre que ambos usen:
- la misma ip
- el mismo puerto
- el mismo protocolo

tarefa 7: ejemplos udp en python
servidor: python3 server_udp.py
client: python3 client_udp.py

comportamentos observados:
1. no existe conexion en udp
2. el servidor usa recvfrom() para identificar al cliente
3. el servidor devuelve siempre respuesta con el prefijo "servidor udp"

tarea 8: chat 1 a 1 en tcp usando select()
servidor: python3 chat_tcp.py
client: python3 chat_tcp.py 172.26.3.144

- un unico archivo funciona como servidor o cliente
- comunicacion interactiva en ambas as direcciones
- uso de select() para leer simultaneamente del teclado y del socket sin bloquear
- el servidor solo acepta una conexion

tarea 9: chat 1 a 1 udp usando select()
servidor: python3 chat_udp.py
client: python3 chat_usp.py 172.26.3.144

- no hay conexion estabelecida
- el servidor "adopta" el primer cliente que le envia un mensaje y conversa solo con el
- se usa select() para gestionar entrada de teclado y reception de datagramas

1- problemas frequentes y soluciones
X el cliente no se conecta
V verifica ip correcta
V puerto correcto
V VM configurada como bridged

X errores de identacion en python
V cada bloque tiene 4 espacios
V no mezclar tabs y espacios 
