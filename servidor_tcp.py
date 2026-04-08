import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 5000

def atender_cliente(conn, addr):
    print(f"[TCP] Iniciando atendimento de {addr}")
    try:
        dados = conn.recv(1024).decode()
        print(f"[TCP] Recebido de {addr}: {dados}")

        time.sleep(2)

        resposta = f"Resposta do servidor TCP para: {dados}"
        conn.sendall(resposta.encode())
        print(f"[TCP] Finalizado atendimento de {addr}")
    except Exception as e:
        print(f"[TCP] Erro com {addr}: {e}")
    finally:
        conn.close()

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"[TCP] Servidor escutando em {HOST}:{PORT}")

    while True:
        conn, addr = servidor.accept()
        thread = threading.Thread(target=atender_cliente, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    iniciar_servidor()
