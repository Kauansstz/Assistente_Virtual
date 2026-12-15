import os
import json
from time import sleep
import importacao as imp



# Abrir o arquivo JSON
with open("project_aurora/aurora/dicionario/dici.json") as arquivo:
    base = json.load(arquivo)

day = imp.Solution()
day.solution()

def loop():
    interpretador = imp.Interpretador()
    executor = imp.Executor()
    while True:
        mensagem = input("R: ").lower().strip()
        intencao = interpretador.identificar_intencao(mensagem)
        if intencao is not None:
            executor.executar(intencao)
        else:
            print("Desculpe! Não consegui identificar o que disse.")
                
if __name__ == "__main__":
    loop()