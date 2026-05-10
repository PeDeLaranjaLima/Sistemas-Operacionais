from Atividade1_Questao2 import ThreadSafeArrayList
import time
import random
import threading

"""
Implementação em classe de uma lista de array simples.
"""

class SimpleArrayList:
    def __init__(self):
        self.data = []
    def get(self, index): return self.data[index]
    def size(self): return len(self.data)
    def add(self, value): self.data.append(value)
    def remove(self, index):
        if self.size() == 0: return None
        else:
            return self.data.pop(index)

"""
Apresenta comparação de desempenho entre a implementação original (representada pela SimpleArrayList)
e a ThreadSafeArrayList para operações de inserção, busca e remoção em diferentes tamanhos de lista.

O comparativo é realizado para tamanhos que variam de 1.000 a 7.500.000 elementos, medindo o tempo gasto
para cada operação em ambas as implementações.
"""

def comparativo():
    tamanhos = [1000, 10000, 100000, 300000, 500000, 750000, 1000000, 3000000, 5000000, 7500000]
    
    print(f"{'Operacao':<10} | {'Tamanho':<8} | {'Original (s)':<15} | {'ThreadSafe (s)':<15}")
    print("-" * 65)

    for tamanho in tamanhos:
        n_ops = tamanho 

        for op_nome in ['Insercao', 'Busca', 'Remocao']:
            lista_simple = SimpleArrayList()
            lista_safe = ThreadSafeArrayList()
            
            for i in range(tamanho):
                lista_simple.data.append(i)
                lista_safe.data.append(i)
            
            #Lista simples
            start = time.perf_counter()
            if op_nome == 'Insercao':
                for i in range(n_ops): lista_simple.add(i)
            elif op_nome == 'Busca':
                for i in range(n_ops): lista_simple.get(random.randint(0, tamanho-1))
            else:
                for i in range(n_ops): lista_simple.remove(-1) 
            t_orig = time.perf_counter() - start
            #Lista ThreadSafe
            start = time.perf_counter()
            if op_nome == 'Insercao':
                for i in range(n_ops): lista_safe.add(i)
            elif op_nome == 'Busca':
                for i in range(n_ops): lista_safe.get(random.randint(0, tamanho-1))
            else:
                for i in range(n_ops): lista_safe.remove(-1)
            t_safe = time.perf_counter() - start

            print(f"{op_nome:<10} | {tamanho:<8} | {t_orig:<15.5f} | {t_safe:<15.5f}")

comparativo()

"""
Resultados observados:
Operacao   | Tamanho  | Original (s)    | ThreadSafe (s) 
-----------------------------------------------------------------
Insercao   | 1000     | 0.00010         | 0.00169        
Busca      | 1000     | 0.00111         | 0.00332        
Remocao    | 1000     | 0.00023         | 0.00154        
Insercao   | 10000    | 0.00097         | 0.01512        
Busca      | 10000    | 0.00996         | 0.02480        
Remocao    | 10000    | 0.00183         | 0.01566        
Insercao   | 100000   | 0.01168         | 0.15310        
Busca      | 100000   | 0.07744         | 0.23568        
Remocao    | 100000   | 0.01865         | 0.14818        
Insercao   | 300000   | 0.03675         | 0.44099        
Busca      | 300000   | 0.21277         | 0.60347        
Remocao    | 300000   | 0.04878         | 0.37893        
Insercao   | 500000   | 0.05449         | 0.63905        
Busca      | 500000   | 0.33098         | 0.95742        
Remocao    | 500000   | 0.07911         | 0.64019        
Insercao   | 750000   | 0.07349         | 0.96369        
Busca      | 750000   | 0.53931         | 1.50195        
Remocao    | 750000   | 0.12082         | 0.97011        
Insercao   | 1000000  | 0.09695         | 1.27371        
Busca      | 1000000  | 0.70313         | 1.94356        
Remocao    | 1000000  | 0.16385         | 1.28082        
Insercao   | 3000000  | 0.29441         | 3.83593        
Busca      | 3000000  | 2.27724         | 6.74021        
Remocao    | 3000000  | 0.51758         | 3.85873        
Insercao   | 5000000  | 0.51423         | 6.37829        
Busca      | 5000000  | 3.84654         | 10.85833       
Remocao    | 5000000  | 0.89077         | 7.31918        
Insercao   | 7500000  | 0.83474         | 11.09106       
Busca      | 7500000  | 7.67021         | 17.94445       
Remocao    | 7500000  | 1.55949         | 13.38202   


Ou seja, dentre os valores testados, os valores máximos obtidos em menos de um segundo, foram:

Utilizando a implementação ThreadSafe:
Insercao: 750000 operaçoes em 0.96s
Busca: 500000 operaçoes em 0.95s
Remocao: 750000 operaçoes em 0.97s

Utilizando a implementação original:
Insercao: 7500000 operaçoes em 0.83s
Busca: 1000000 operaçoes em 0.70s
Remocao: 5000000 operaçoes em 0.89s
"""


"""Implementação da classe Vector equivalente à classe java,
utilizando a lista nativa do Python para armazenar os elementos."""

class Vector:
    def __init__(self, initial_capacity=10, capacity_increment=0):
        self._data = [None] * initial_capacity
        self._element_count = 0
        self._capacity_increment = capacity_increment
        self._lock = threading.RLock()

    def add(self, element):
        """Adiciona um elemento ao final do vetor."""
        with self._lock:
            if self._element_count == len(self._data):
                self._resize()
            self._data[self._element_count] = element
            self._element_count += 1
            return True

    def add_element(self, obj):
        """Alias para add, seguindo a nomenclatura legada do Java."""
        self.add(obj)

    def get(self, index):
        """Retorna o elemento na posição especificada."""
        with self._lock:
            self._check_index(index)
            return self._data[index]

    def element_at(self, index):
        """Alias para get."""
        return self.get(index)

    def remove(self, index):
        """Remove e retorna o elemento na posição especificada."""
        with self._lock:
            self._check_index(index)
            old_value = self._data[index]
            for i in range(index, self._element_count - 1):
                self._data[i] = self._data[i+1]
            self._element_count -= 1
            self._data[self._element_count] = None
            return old_value

    def size(self):
        """Retorna o número de componentes no vetor."""
        with self._lock:
            return self._element_count

    def capacity(self):
        """Retorna a capacidade atual do vetor."""
        with self._lock:
            return len(self._data)

    def is_empty(self):
        """Verifica se o vetor está vazio."""
        with self._lock:
            return self._element_count == 0

    def _resize(self):
        """Lógica de redimensionamento similar ao Java."""
        new_capacity = len(self._data)
        if self._capacity_increment > 0:
            new_capacity += self._capacity_increment
        else:
            new_capacity *= 2
        
        if new_capacity == 0:
            new_capacity = 1
            
        new_data = [None] * new_capacity
        for i in range(self._element_count):
            new_data[i] = self._data[i]
        self._data = new_data

    def _check_index(self, index):
        if index < 0 or index >= self._element_count:
            raise IndexError(f"Index: {index}, Size: {self._element_count}")

    def __str__(self):
        with self._lock:
            return "[" + ", ".join(str(self._data[i]) for i in range(self._element_count)) + "]"

"""Definição de multithreading para realizar operações concorrentes em Vector e ThreadSafeArrayList"""

def run_multithreaded(target_list, op_type, n_ops, n_threads, current_size):
    threads = []
    ops_per_thread = n_ops // n_threads

    def worker():
        for _ in range(ops_per_thread):
            if op_type == 'Insercao':
                target_list.add(random.randint(0, 1000))
            elif op_type == 'Busca':
                target_list.get(random.randint(0, current_size - 1))
            elif op_type == 'Remocao':
                try:
                    target_list.remove(0)
                except IndexError:
                    break

    start = time.perf_counter()
    for _ in range(n_threads):
        t = threading.Thread(target=worker)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    return time.perf_counter() - start

"""
Comparativo de desempenho entre Vector e ThreadSafeArrayList utilizando 16 threads
para realizar operações de inserção, busca e remoção.

O comparativo também é realizado para tamanhos que variam de 1.000 a 7.500.000 elementos,
medindo o tempo gasto para cada operação em ambas as implementações.
"""


def comparativo_concorrente():
    tamanhos = [1000, 10000, 100000]
    n_threads = 16
    
    print(f"Comparacao com {n_threads} Threads Concorrentes")
    print(f"{'Operacao':<10} | {'Tamanho':<8} | {'Vector (s)':<12} | {'TSArrayList (s)':<15} | {'V-OPS':<10} | {'TS-OPS'}")
    print("-" * 95)

    for tamanho in tamanhos:
        n_ops = (tamanho // n_threads) * n_threads
        for op in ['Insercao', 'Busca', 'Remocao']:
            vec = Vector(initial_capacity=tamanho + n_ops)
            tsa = ThreadSafeArrayList()
            for i in range(tamanho):
                vec.add(i)
                tsa.add(i)
            
            #Vector
            t_vec = run_multithreaded(vec, op, n_ops, n_threads, tamanho)
            ops_vec = n_ops / t_vec
            #ThreadSafeArrayList
            t_tsa = run_multithreaded(tsa, op, n_ops, n_threads, tamanho)
            ops_tsa = n_ops / t_tsa

            print(f"{op:<10} | {tamanho:<8} | {t_vec:<12.5f} | {t_tsa:<15.5f} | {int(ops_vec):<10} | {int(ops_tsa)}")

comparativo_concorrente()

""" 
Resultados observados:

Operacao   | Tamanho  | Vector (s)   | TSArrayList (s) | V-OPS      | TS-OPS
-----------------------------------------------------------------------------------------------
Insercao   | 1000     | 0.01628      | 0.01073         | 60934      | 92487
Busca      | 1000     | 0.00399      | 0.00556         | 248546     | 178478
Remocao    | 1000     | 0.03294      | 0.00418         | 30114      | 237383
Insercao   | 10000    | 0.01167      | 0.02070         | 856831     | 482984
Busca      | 10000    | 0.01315      | 0.02296         | 760624     | 435449
Remocao    | 10000    | 3.26354      | 0.03033         | 3064       | 329670
Insercao   | 100000   | 0.11050      | 0.23426         | 905007     | 426874
Busca      | 100000   | 0.14154      | 0.26920         | 706508     | 371473
Remocao    | 100000   | 295.81263    | 1.12966         | 338        | 88522

Ou seja, dentre os valores testados, os valores máximos obtidos em menos de um segundo, foram:
Utilizando a implementação Vector:
Insercao: 100000 operaçoes em 0.11s
Busca: 100000 operaçoes em 0.14s
Remocao: 10000 operaçoes em 0.03294s

Utilizando a implementação ThreadSafeArrayList:
Insercao: 100000 operaçoes em 0.23s
Busca: 100000 operaçoes em 0.26s
Remocao: 10000 operaçoes em 0.03s
"""