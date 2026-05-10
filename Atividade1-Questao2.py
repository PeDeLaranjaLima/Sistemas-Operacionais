import threading
import time
import random


"""
Controle manual de:
- leitores ativos
- escritor ativo

Pegando o exemplo do slide como base, a questão é seria como finalizar as leituras, e escrevar, essa é a RC,
que impede todas as leituras, até que depois disso ele libera para os leitores

"""

class ThreadSafeArrayList:
    def __init__(self):
        self.data = []

        self.lock = threading.Lock()
        self.cond = threading.Condition(self.lock)

        self.leitores = 0
        self.escrevendo = False

    # Controle de leitura
    def iniciar_leitura(self):
        with self.cond:
            while self.escrevendo: # Enquanto escreve, não pode ler, até terminar
                self.cond.wait()
            self.leitores += 1 # Vai adicionando na fila de leitores atrás/depois do escritor 

    def finalizar_leitura(self):
        with self.cond:
            self.leitores -= 1 # Se leu, decrementa a lista d eleitores
            if self.leitores == 0:
                self.cond.notify_all() # Se não tem ninguém lendo, pode chamar qualquer operação de escrita

    # Controle de escrita
    def iniciar_escrita(self):
        with self.cond:
            # Vários leitores podem acessar ao mesmo tempo são permitidas, só bloqueiam se houver um escritor ativo
            while self.escrevendo or self.leitores > 0: # Não pode escrever se já tem alguém escrevendo ou lendo
                self.cond.wait()
            self.escrevendo = True # Alguém está escrevendo

    def finalizar_escrita(self):
        with self.cond:
            self.escrevendo = False # Alguém parou de escrever
            self.cond.notify_all() # Informa a todos que podem ler, ou escrever

    # Operações
    def get(self, index):
        self.iniciar_leitura()
        try:
            return self.data[index] # Retorna o dado e o leitor
        finally:
            self.finalizar_leitura() # Se não cair nesse caso, finaliza a leitura

    def size(self):
        self.iniciar_leitura()
        try:
            return len(self.data)
        finally:
            self.finalizar_leitura()

    def add(self, value):
        self.iniciar_escrita()
        try:
            self.data.append(value)
        finally:
            self.finalizar_escrita()

    def remove(self, index):
        self.iniciar_escrita()
        try:
            return self.data.pop(index)
        finally:
            self.finalizar_escrita()


### Aqui começa o uso das definições acima

lista = ThreadSafeArrayList()

def leitor(id):
    for _ in range(5):
        if lista.size() > 0:
            valor = lista.get(0)
            print(f"[Leitor {id}] Leu: {valor}")
        time.sleep(random.uniform(0.5, 1.5))

def escritor(id):
    for i in range(5):
        lista.add(f"{id}-{i}")
        print(f"[Escritor {id}] Adicionou: {id}-{i}")
        time.sleep(random.uniform(0.5, 1.5))

threads = []

# Seguem uma lógica semelhante ao java
for i in range(3):
    threads.append(threading.Thread(target=leitor, args=(i,)))

for i in range(2):
    threads.append(threading.Thread(target=escritor, args=(i,)))

for t in threads:
    t.start()

for t in threads:
    t.join()