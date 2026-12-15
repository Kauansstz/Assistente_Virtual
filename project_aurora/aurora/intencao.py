
import json


class Interpretador:

    def __init__(self):
        with open(
            "project_aurora/aurora/dicionario/dici.json",
            encoding="utf-8"
        ) as arquivo:
            self.base = json.load(arquivo)

    def identificar_intencao(self, mensagem):
        mensagem = mensagem.lower().strip()
        melhor_intencao = None
        maior_tamanho = 0

        for intencao, frases in self.base["dic"].items():
            for frase in frases:
                if frase in mensagem:
                    tamanho_frase = len(frase)

                    if tamanho_frase > maior_tamanho:
                        maior_tamanho = tamanho_frase
                        melhor_intencao = intencao

        return melhor_intencao
