from pydantic import BaseModel, Field

class Pessoa(BaseModel):
    nome: str
    senha: str = Field(exclude=True)
    confirmacao_senha: str = Field(exclude=True)
    idade: int
    email: str
    genero: str