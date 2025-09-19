from src.config import db
from pony.orm import Required, Optional, Set


class Filme(db.Entity):
    titulo = Required(str)
    genero = Required(str)
    ano = Required(int)
    sinopse = Optional(str)

    categoria = Optional("Categoria")
    autor = Optional("Autor")
    avaliacoes = Set("Avaliacao")


class Autor(db.Entity):
    nome = Required(str)
    biografia = Optional(str)
    filmes = Set("Filme")


class Usuario(db.Entity):
    nome = Required(str)
    email = Required(str, unique=True)
    senha = Required(str)
    avaliacoes = Set("Avaliacao")


class Categoria(db.Entity):
    nome = Required(str)
    filmes = Set("Filme")


class Avaliacao(db.Entity):
    nota = Required(int)
    comentario = Optional(str)
    filme = Required("Filme")
    usuario = Required("Usuario")

from src.config import db

# suas classes aqui ...

# No final, após definir todas as classes
db.generate_mapping(create_tables=True)
