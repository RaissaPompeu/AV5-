# tests/test_models.py
import pytest
from pony.orm import db_session, rollback, set_sql_debug
from src.config import db
from src.model.classes import Filme, Autor, Usuario, Categoria, Avaliacao

# Habilita logs SQL se quiser debugar
# set_sql_debug(True)

# Banco de dados temporário para testes
@pytest.fixture(scope="module", autouse=True)
def setup_database():
    db.bind(provider='sqlite', filename=':memory:', create_db=True)
    db.generate_mapping(create_tables=True)
    yield
    db.drop_all_tables(with_all_data=True)

# Usar rollback para desfazer após cada teste
@pytest.fixture(autouse=True)
def db_session_fixture():
    with db_session:
        yield
        rollback()  # desfaz qualquer operação após cada teste


def test_criar_filme():
    with db_session:
        filme = Filme(titulo="Matrix", genero="Ficção", ano=1999, sinopse="Neo descobre a verdade.")
        assert filme.titulo == "Matrix"
        assert filme.ano == 1999


def test_criar_autor_e_filme():
    with db_session:
        autor = Autor(nome="Wachowski", biografia="Diretores de Matrix")
        filme = Filme(titulo="Matrix", genero="Ficção", ano=1999, autor=autor)
        assert filme.autor == autor
        assert autor.filmes.first() == filme


def test_usuario_unico_email():
    with db_session:
        Usuario(nome="João", email="joao@email.com", senha="1234")
        with pytest.raises(Exception):  # Email deve ser único
            Usuario(nome="João2", email="joao@email.com", senha="1234")


def test_avaliacao_relacionamentos():
    with db_session:
        usuario = Usuario(nome="Maria", email="maria@email.com", senha="senha123")
        filme = Filme(titulo="Titanic", genero="Drama", ano=1997)
        avaliacao = Avaliacao(nota=5, comentario="Ótimo filme!", usuario=usuario, filme=filme)
        assert avaliacao.filme == filme
        assert avaliacao.usuario == usuario
        assert filme.avaliacoes.first() == avaliacao
        assert usuario.avaliacoes.first() == avaliacao


def test_filme_com_categoria():
    with db_session:
        cat = Categoria(nome="Clássicos")
        filme = Filme(titulo="Casablanca", genero="Romance", ano=1942, categoria=cat)
        assert filme.categoria == cat
        assert cat.filmes.first() == filme


def test_falha_campo_obrigatorio():
    with pytest.raises(Exception):
        with db_session:
            Filme(genero="Ação", ano=2020)  # Faltando "titulo"
