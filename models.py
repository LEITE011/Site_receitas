# importar biblioteca
from sqlalchemy import Column, DateTime, func, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# criar conexao com base de dados
engine = create_engine('mysql+pymysql://root:senaisp@localhost:3306/portal')

# configurar seçoes locais
local_secao = sessionmaker(bind=engine)
Base = declarative_base()


# base
class receita(Base):
    __tablename__ = 'receita'
    id_receita = Column(Integer, primary_key=True)
    titulo = Column(String(50), nullable=False)
    descricao = Column(String(100), nullable=True)
    tempo_preparo_min = Column(String(100), nullable=True)
    dificuldade = Column(String(100), nullable=True)
    custo = Column(String(100), nullable=True)

    def __repr__(self):
        return f'<Usuario(id_receita={self.id_receita}, titulo={self.titulo}, descricao={self.descricao}, tempo_preparo_min={self.tempo_preparo_min}, dificuldade={self.dificuldade}, custo={self.custo})>'


class ingrediente(Base):
    __tablename__ = 'ingrediente'
    id = Column(Integer, primary_key=True)
    nome = Column(String(80))
    unidade_base = Column(String(80))

    def __repr__(self):
        return f'<ingrediente: {self.nome}, Pessoa: {self.unidade_base}>'




