import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 5000
N_REQUISICOES = 50

def enviar_requisicao(i):
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORT))

        mensagem = f"Mensagem TCP {i}"
        inicio = time.time()

        cliente.sendall(mensagem.encode())
        resposta = cliente.recv(1024).decode()

        fim = time.time()
        print(f"[TCP CLIENTE {i}] Resposta: {resposta} | Tempo: {fim - inicio:.2f}s")

        cliente.close()
    except Exception as e:
        print(f"[TCP CLIENTE {i}] Erro: {e}")

def main():
    threads = []
    inicio_total = time.time()

    for i in range(N_REQUISICOES):
        t = threading.Thread(target=enviar_requisicao, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    fim_total = time.time()
    print(f"\n[TCP CLIENTE] Total de {N_REQUISICOES} requisições concluídas em {fim_total - inicio_total:.2f}s")

if __name__ == "__main__":
    main()
