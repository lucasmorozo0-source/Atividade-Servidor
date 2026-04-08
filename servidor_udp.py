import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 6000

def atender_requisicao(servidor, dados, addr):
    mensagem = dados.decode()
    print(f"[UDP] Iniciando atendimento de {addr}: {mensagem}")

    time.sleep(2)

    resposta = f"Resposta do servidor UDP para: {mensagem}"
    servidor.sendto(resposta.encode(), addr)

    print(f"[UDP] Finalizado atendimento de {addr}")

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    servidor.bind((HOST, PORT))

    print(f"[UDP] Servidor escutando em {HOST}:{PORT}")

    while True:
        dados, addr = servidor.recvfrom(1024)
        thread = threading.Thread(target=atender_requisicao, args=(servidor, dados, addr))
        thread.start()

if __name__ == "__main__":
    iniciar_servidor()
