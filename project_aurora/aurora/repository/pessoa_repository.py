
import json
from project_aurora.aurora.model.pessoa import Pessoa

class PessoaRepo:

    @staticmethod
    def from_dict(data):
        return Pessoa(**data)

    @staticmethod
    def carregar_dados(arquivo):
        try:
            with open(arquivo, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    @staticmethod
    def salvar_dados(arquivo, dados):
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    @staticmethod
    def adicionar_pessoa(pessoa: Pessoa, arquivo="info.json"):
        dados = PessoaRepo.carregar_dados(arquivo)
        dados.append(pessoa.model_dump())
        PessoaRepo.salvar_dados(arquivo, dados)

    @staticmethod
    def exibir_dados(arquivo="info.json"):
        dados = PessoaRepo.carregar_dados(arquivo)

        for data in dados:
            pessoa = PessoaRepo.from_dict(data)

            print(
                f"Nome: {pessoa.nome}, "
                f"Idade: {pessoa.idade}, "
                f"Email: {pessoa.email}, "
                f"Gênero: {pessoa.genero}"
            )
