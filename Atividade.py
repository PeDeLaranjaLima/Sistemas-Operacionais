import threading
import time
import random

# Configurações
MAX_CLIENTES = 10

# "ArrayList" compartilhado (lista protegida)
fila = []

lock = threading.Lock()
cond = threading.Condition(lock)

cliente_id = 1


def barbeiro(id_barbeiro):
    while True:
        with cond:
            while len(fila) == 0:
                print(f"[Barbeiro {id_barbeiro}] Dormindo... 😴")
                cond.wait()

            cliente = fila.pop(0)
            print(f"[Barbeiro {id_barbeiro}] Atendendo cliente {cliente}")

            cond.notify_all()

        # corte de cabelo (fora da região crítica)
        tempo = random.randint(5, 15)
        print(f"[Barbeiro {id_barbeiro}] Cortando cabelo do cliente {cliente} ({tempo}s)")
        time.sleep(tempo)

        print(f"[Barbeiro {id_barbeiro}] Finalizou cliente {cliente} ✅")


def gerador_clientes():
    global cliente_id

    while True:
        time.sleep(random.randint(4, 6))

        with cond:
            if len(fila) >= MAX_CLIENTES:
                print(f"[Cliente {cliente_id}] Barbearia cheia! Indo embora ❌")
            else:
                fila.append(cliente_id)
                print(f"[Cliente {cliente_id}] Entrou na fila. Total: {len(fila)}")

                cond.notify_all()

            cliente_id += 1


# Criando threads
barbeiros = [
    threading.Thread(target=barbeiro, args=(1,)),
    threading.Thread(target=barbeiro, args=(2,))
]

gerador = threading.Thread(target=gerador_clientes)

# Iniciando
for b in barbeiros:
    b.daemon = True
    b.start()

gerador.daemon = True
gerador.start()

# Mantém o programa rodando
while True:
    time.sleep(1)