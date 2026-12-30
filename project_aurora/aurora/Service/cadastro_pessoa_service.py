from project_aurora.aurora.exception.InvalidMatchException import InvalidMatchException
from project_aurora.aurora.exception.InvalidFieldLengthException import InvalidFieldLengthException
from project_aurora.aurora.model.pessoa import Pessoa
from project_aurora.aurora.repository.pessoa_repository import PessoaRepo
import re

class Cadastro:
    @staticmethod
    def validaEmail(email: str) -> None:
        if email is None:
            raise ValueError("O campo e-mail não pode ser nulo.")
    
        regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        if not bool(re.match(regex, email)):
            raise InvalidMatchException("E-mail inválido.")
        
    @staticmethod
    def validaIdade(idade: int) -> None:
        if idade is None:
            raise ValueError("O campo idade não pode ser nulo.")
        if idade < 18:
            raise InvalidFieldLengthException("Idade insuficiente para realizar o cadastro na plataforma.")
        
    @staticmethod
    def validaNome(nome: str) -> None:
        if nome is None:
            raise ValueError("O campo Nome não pode ser nulo.")
        if len(nome) <= 3 or len(nome) >= 64:
            raise InvalidFieldLengthException("O nome deve possuir entre 3 e 64 caracteres.")

    @staticmethod
    def validaSenha(senha, confirm_senha) -> None:
        if senha is None or confirm_senha is None:
            raise ValueError("O campo senha ou o campo confirmar senha não pode ser nulo.")
        if not bool(re.match(senha, confirm_senha)):
            raise InvalidMatchException("A confirmação de senha não corresponde à senha informada.")

    @staticmethod
    def show_data(info:Pessoa):
        while True:
            print(
                f"""
                Informações coletadas:

                Nome: {info.nome}
                Idade: {info.idade}
                E-mail: {info.email}
                Gênero: {info.genero}
                """
            )

            response = input(
                "As informações estão corretas? [S] Sim / [N] Não: "
            ).lower().strip()

            match response:
                case "s":
                    print("Cadastro completado!")
                    return True

                case "n":
                    Cadastro.edit_data(info)

                case _:
                    print("Opção inválida. Digite S ou N.")

    @staticmethod
    def edit_data(pessoa: Pessoa):
        print("""
        Qual informação deseja corrigir?

        [1] Nome
        [2] Idade
        [3] E-mail
        [4] Gênero
        """)

        response = input("Escolha uma opção: ")

        match response:
            case "1":
                novo_nome = input("Informe o novo nome: ")
                Cadastro.validaNome(novo_nome)
                pessoa.nome = novo_nome

            case "2":
                nova_idade = int(input("Informe a nova idade: "))
                Cadastro.validaIdade(nova_idade)
                pessoa.idade = nova_idade

            case "3":
                novo_email = input("Informe o novo e-mail: ")
                Cadastro.validaEmail(novo_email)
                pessoa.email = novo_email

            case "4":
                novo_genero = input("Informe o novo gênero: ")
                pessoa.genero = novo_genero

            case _:
                print("Opção inválida.")
                return pessoa

        return pessoa
    
    def validarInfo(info: Pessoa ) -> Pessoa:
        Cadastro.validaNome(info.nome)
        Cadastro.validaIdade(info.idade)
        Cadastro.validaEmail(info.email)
        Cadastro.validaSenha(info.senha, info.confirmacao_senha)
        Cadastro.show_data(info)
        return PessoaRepo.adicionar_pessoa(info)