import threading
import time
import random


""" 
Implementação de um controlador de acesso a um banco de dados,
trazendo a lógica de semáforo para limitar o número de leitores simultâneos,
e um lock para garantir a exclusividade dos escritores.

Foi implementada uma fila de solicitações de escrita para evitar
inanição dos escritores, garantindo que eles tenham acesso ao recurso
mesmo com muitos leitores ativos.
"""

class DatabaseController:
    def __init__(self):
        self.write_lock = threading.Lock() 
        self.read_limit = threading.Semaphore(10)
        self.writer_request = threading.Lock()
        
        self.readers_count = 0
        self.counter_lock = threading.Lock()
        
        self.data = []

    def read(self, thread_id):
        with self.writer_request:
            pass
            
        with self.read_limit:
            with self.counter_lock:
                self.readers_count += 1
                if self.readers_count == 1:
                    self.write_lock.acquire() 
                
            print(f"[Leitor {thread_id}] Lendo... (Ativos: {self.readers_count})")
            time.sleep(random.uniform(0.1, 0.5)) 

            with self.counter_lock:
                self.readers_count -= 1
                if self.readers_count == 0:
                    self.write_lock.release()
            
            print(f"[Leitor {thread_id}] Saiu.")

    def _write_op(self, thread_id, op_name, value=None):
        print(f"--- [Escritor {thread_id}] REQUISITOU ACESSO ---")
        
        with self.writer_request:
            with self.write_lock:
                print(f" >>> [Escritor {thread_id}] OPERANDO EM MODO EXCLUSIVO...")
                time.sleep(1.0)
                if op_name == "CREATE": self.data.append(value)
                print(f" <<< [Escritor {thread_id}] FINALIZOU E LIBEROU.")

    def create(self, t_id, val): self._write_op(t_id, "CREATE", val)
    def update(self, t_id, val): self._write_op(t_id, "UPDATE", val)
    def delete(self, t_id):      self._write_op(t_id, "DELETE")

def teste_controller():
    db = DatabaseController()
    threads = []

    for i in range(12):
        t = threading.Thread(target=db.read, args=(f"L{i}",))
        threads.append(t)

    tw = threading.Thread(target=db.create, args=("W1", "Registro_A"))
    threads.append(tw)
    
    # Adição de mais um escritor para testar a exclusividade
    tw2 = threading.Thread(target=db.create, args=("W2", "Registro_B"))
    threads.append(tw2)
    
    # Adição de mais leitores para testar o semaforo
    for i in range(12):
        t = threading.Thread(target=db.read, args=(f"L{i}",))
        threads.append(t)
    
    # Adição de mais um escritor para testar a prevenção de inanição
    tw3 = threading.Thread(target=db.create, args=("W3", "Registro_C"))
    threads.append(tw3)

    for t in threads: t.start()
    for t in threads: t.join()


teste_controller()


"""
Resultados obtidos:
[Leitor L0] Lendo... (Ativos: 1)
[Leitor L1] Lendo... (Ativos: 2)
[Leitor L2] Lendo... (Ativos: 3)
[Leitor L3] Lendo... (Ativos: 4)
[Leitor L4] Lendo... (Ativos: 5)
[Leitor L5] Lendo... (Ativos: 6)
[Leitor L6] Lendo... (Ativos: 7)
[Leitor L7] Lendo... (Ativos: 8)
[Leitor L8] Lendo... (Ativos: 9)
[Leitor L9] Lendo... (Ativos: 10)
--- [Escritor W1] REQUISITOU ACESSO ---
--- [Escritor W2] REQUISITOU ACESSO ---
--- [Escritor W3] REQUISITOU ACESSO ---
[Leitor L5] Saiu.
[Leitor L10] Lendo... (Ativos: 10)
[Leitor L6] Saiu.
[Leitor L11] Lendo... (Ativos: 10)
[Leitor L0] Saiu.
[Leitor L8] Saiu.
[Leitor L10] Saiu.
[Leitor L9] Saiu.
[Leitor L1] Saiu.
[Leitor L7] Saiu.
[Leitor L4] Saiu.
[Leitor L3] Saiu.
[Leitor L2] Saiu.
[Leitor L11] Saiu.
 >>> [Escritor W1] OPERANDO EM MODO EXCLUSIVO...
 <<< [Escritor W1] FINALIZOU E LIBEROU.
 >>> [Escritor W2] OPERANDO EM MODO EXCLUSIVO...
 <<< [Escritor W2] FINALIZOU E LIBEROU.
[Leitor L0] Lendo... (Ativos: 1)
[Leitor L1] Lendo... (Ativos: 2)
[Leitor L2] Lendo... (Ativos: 3)
[Leitor L3] Lendo... (Ativos: 4)[Leitor L4] Lendo... (Ativos: 5)

[Leitor L5] Lendo... (Ativos: 6)
[Leitor L6] Lendo... (Ativos: 7)[Leitor L7] Lendo... (Ativos: 8)[Leitor L8] Lendo... (Ativos: 9)
[Leitor L9] Lendo... (Ativos: 10)


[Leitor L0] Saiu.
[Leitor L10] Lendo... (Ativos: 10)
[Leitor L9] Saiu.
[Leitor L11] Lendo... (Ativos: 10)
[Leitor L6] Saiu.
[Leitor L8] Saiu.
[Leitor L2] Saiu.
[Leitor L11] Saiu.
[Leitor L5] Saiu.
[Leitor L3] Saiu.
[Leitor L7] Saiu.
[Leitor L10] Saiu.
[Leitor L1] Saiu.
[Leitor L4] Saiu.
 >>> [Escritor W3] OPERANDO EM MODO EXCLUSIVO...
 <<< [Escritor W3] FINALIZOU E LIBEROU.

"""