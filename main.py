import random
import simpy
import statistics
import matplotlib.pyplot as plt

interval = 10
RAM = 100
CPU = 1
ICPU = 3

random.seed(42)

class Computadora:
    def __init__(self, env, num_procesadores, ram_total):
        self.env = env
        self.procesadores = simpy.Resource(env, capacity=num_procesadores)
        self.ram = simpy.Container(env, init=ram_total, capacity=ram_total)

def proceso(env, computadora, memoria, instrucciones, tiempos, icpu):
    estado = "NEW"
    llegada = env.now
    yield computadora.ram.get(memoria)
    estado = "READY"
    while instrucciones > 0:
            with computadora.procesadores.request() as req:
                yield req
                estado = "RUNNING"

                yield env.timeout(1)
                ejecutadas = min(icpu, instrucciones)
                instrucciones -= ejecutadas

            if instrucciones > 0:
                evento = random.randint(1, 21)

                if evento == 1:
                    estado = "WAITING"
                    yield env.timeout(1)
                    estado = "READY"
                elif evento == 2:
                    estado = "READY"
                else:
                    estado = "READY"

    estado = "TERMINATED"
    yield computadora.ram.put(memoria)
    fin = env.now
    tiempo_total = fin - llegada
    tiempos.append(tiempo_total)

def generar_procesos(env, computadora, n, tiempos, interval, icpu):
    for i in range(n):
        memoria = random.randint(1, 10)
        instrucciones = random.randint(1, 10)
        env.process(proceso(env, computadora, memoria, instrucciones, tiempos, icpu))
        yield env.timeout(random.expovariate(1.0 / interval))

def simular(n, interval, ram, cpu, icpu):
    random.seed(42)
    tiempos = []

    env = simpy.Environment()
    computadora = Computadora(env, cpu, ram)

    env.process(generar_procesos(env, computadora, n, tiempos, interval, icpu))
    env.run()

    promedio = statistics.mean(tiempos)
    desviacion = statistics.stdev(tiempos)

    return promedio, desviacion



def correr_escenario(nombre, interval, ram, cpu, icpu):
    cantidades = [25, 50, 100, 150, 200]
    promedios = []

    print(f"\nEscenario: {nombre}")
    print("Procesos | Promedio | Desviación")

    for n in cantidades:
        promedio, desviacion = simular(n, interval, ram, cpu, icpu)
        promedios.append(promedio)
        print(f"{n:8} | {promedio:.4f} | {desviacion:.4f}")

    plt.figure()
    plt.plot(cantidades, promedios, marker="o")
    plt.xlabel("Número de procesos")
    plt.ylabel("Tiempo promedio")
    plt.title(nombre)
    plt.grid(True)
    plt.show()

# PARTE 1
correr_escenario("Base - interval=10, RAM=100, CPU=1, ICPU=3", interval=10, ram=100, cpu=1, icpu=3)

# PARTE 2
correr_escenario("Carga media - interval=5, RAM=100, CPU=1, ICPU=3", interval=5, ram=100, cpu=1, icpu=3)
correr_escenario("Carga alta - interval=1, RAM=100, CPU=1, ICPU=3", interval=1, ram=100, cpu=1, icpu=3)

# PARTE 3A
correr_escenario("RAM 200 - interval=10", interval=10, ram=200, cpu=1, icpu=3)
correr_escenario("RAM 200 - interval=5", interval=5, ram=200, cpu=1, icpu=3)
correr_escenario("RAM 200 - interval=1", interval=1, ram=200, cpu=1, icpu=3)

# PARTE 3B
correr_escenario("CPU rápido ICPU=6 - interval=10", interval=10, ram=100, cpu=1, icpu=6)
correr_escenario("CPU rápido ICPU=6 - interval=5", interval=5, ram=100, cpu=1, icpu=6)
correr_escenario("CPU rápido ICPU=6 - interval=1", interval=1, ram=100, cpu=1, icpu=6)

# PARTE 3C
correr_escenario("2 procesadores - interval=10", interval=10, ram=100, cpu=2, icpu=3)
correr_escenario("2 procesadores - interval=5", interval=5, ram=100, cpu=2, icpu=3)
correr_escenario("2 procesadores - interval=1", interval=1, ram=100, cpu=2, icpu=3)
