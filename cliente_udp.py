import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 6000
N_REQUISICOES = 50

def enviar_requisicao(i):
    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        cliente.settimeout(5)

        mensagem = f"Mensagem UDP {i}"
        inicio = time.time()

        cliente.sendto(mensagem.encode(), (HOST, PORT))
        resposta, _ = cliente.recvfrom(1024)

        fim = time.time()
        print(f"[UDP CLIENTE {i}] Resposta: {resposta.decode()} | Tempo: {fim - inicio:.2f}s")

        cliente.close()
    except Exception as e:
        print(f"[UDP CLIENTE {i}] Erro: {e}")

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
    print(f"\n[UDP CLIENTE] Total de {N_REQUISICOES} requisições concluídas em {fim_total - inicio_total:.2f}s")

if __name__ == "__main__":
    main()
