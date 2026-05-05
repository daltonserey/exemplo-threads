import os
import time
import random
from threading import Thread

def cronometra_e_sai():
    hora_inicial = time.time()
    hora_final = hora_inicial + 10
    while True:
        agora = time.time()
        if agora > hora_final:
            print("\nTempo esgotado!!!")
            print("\nVocê perdeu!!!")
            os._exit(0)
        time.sleep(0.1)


def main():
    num_tentativas = 0
    numero = random.randint(1, 100)
    print("(Digite -1 para terminar)")

    Thread(target=cronometra_e_sai, daemon=True).start()
    while True:
        tentativa = int(input("Adivinhe o número que eu pensei: "))
        num_tentativas += 1
        if tentativa == -1: break

        if tentativa == numero:
            print(f"Acertou em {num_tentativas}!")
            num_tentativas = 0
            break

        elif numero > tentativa:
            print("Tente um número maior!\n")

        elif numero < tentativa:
            print("Tente um número menor!\n")

    print("Tchau")


main()
