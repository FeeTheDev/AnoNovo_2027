import os
import random
import time

os.system("")  # liga as cores no Windows

print("C:\\> ping feliz.ano.novo.2027")

# respostas do ping
for meta in ["saude", "estudos", "estagio", "projetos", "conquistas"]:
    print("Resposta de 2027:", meta, "- tempo =", random.randint(1, 20), "ms")
    time.sleep(0.7)

print("Enviados = 5, Recebidos = 5, Perdidos = 0")

print("\033[93m")
for numero in range(10, 0, -1):
    print("Conectando em", numero)
    time.sleep(1)

cores = ["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m"]

for i in range(40):
    espaco = " " * random.randint(0, 20)
    print(random.choice(cores) + espaco + "*     .    +      o     .    *")
    time.sleep(0.08)

print("\033[93m")
print("="*50)
print(f"{'CONEXÃO ESTABELECIDA COM 2027!':^50}")
print(f"{'FELIZ ANO NOVO!':^50}")
print("="*50)
print("\033[0m")