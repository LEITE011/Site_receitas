from sqlalchemy.exc import SQLAlchemyError

from models import local_secao, Pessoa, Atividade
from sqlalchemy import select

def criar_pessoas():
    db_session = local_secao()
    nome = input('Nome: ')
    cpf = input('CPF: ')
    sobrenome = input('Sobrenome: ')
    nova_pessoa = Pessoa (nome=nome, cpf=cpf, sobrenome=sobrenome)
    db_session.add(nova_pessoa)
    db_session.commit()

def criar_atividades():
    db_session = local_secao()
    nome = input('Nome: ')
    pessoa = int(input('pessoa_id: '))
    nova_atividade = Atividade(nome=nome, pessoa_id=pessoa)
    db_session.add(nova_atividade)
    db_session.commit()


def listar_pessoas():
    db_session = local_secao()
    dados_pessoas = select(Pessoa)
    resultado = db_session.execute(dados_pessoas).fetchall()
    print(resultado)

def listar_atividades():
    db_session = local_secao()
    dados_atividades = select(Atividade)
    resultado = db_session.execute(dados_atividades).fetchall()
    print(resultado)

def buscar_atividade():
    db_session = local_secao()
    listar_atividades()
    id_ativiades = input('ID: ')
    dados_atividade = select(Atividade).where(Atividade.pessoa_id == id_ativiades)
    resultado = db_session.execute(dados_atividade).scalar()
    print(resultado)

def buscar_pessoa():
    db_session = local_secao()
    listar_pessoas()
    cpf = input('CPF: ')
    dados_pessoa = select(Pessoa).where(Pessoa.cpf == cpf)
    resultado = db_session.execute(dados_pessoa).scalar()
    print(resultado)


def atualizar_pessoa():
    db_session = local_secao()
    listar_pessoas()
    id = int(input('ID: '))
    pessoa_info = select(Pessoa).where(Pessoa.id == id)
    result = db_session.execute(pessoa_info).scalar()
    novo_nome = input(f'nome atual: {result.nome} Nome Novo: ')
    novo_cpf = input(f'CPF atual: {result.cpf} CPF: ')
    novo_sobr = input(f'Sobrenome atual: {result.sobrenome} Sobrenome: ')
    if novo_nome:
        result.nome = novo_nome
    if novo_cpf:
        result.cpf = novo_cpf
    if novo_sobr:
        result.sobrenome = novo_sobr
        db_session.commit()




def deletar_pessoa():
    db_session = local_secao()
    cpf = input('CPF: ')
    dados_pessoa = select (Pessoa).where (Pessoa.cpf == cpf)
    # one_or_none() ou first()
    # pois eles retornam o objeto completo ou None se não encontrado.
    resultado = db_session.execute(dados_pessoa).scalar_one_or_none()
    try:
        if resultado:
            db_session.delete(resultado)
            db_session.commit()
            print(f'Pessoa com CPF {cpf} deletada com sucesso.')
        else:
            print(f'Nenhuma pessoa encontrada com CPF: {cpf}.')
    except SQLAlchemyError as e:
        db_session.rollback()
        print(f'Erro ao tentar deletar a pessoa: {e}')
    finally:
        db_session.close()

def deletar_atividade():
    db_session = local_secao()
    id = input('ID: ')
    dados_atividade = select (Atividade).where (Atividade.id == id)
    # one_or_none() ou first()
    # pois eles retornam o objeto completo ou None se não encontrado.
    resultado = db_session.execute(dados_atividade).scalar_one_or_none()
    try:
        if resultado:
            db_session.delete(resultado)
            db_session.commit()
            print(f'Pessoa com CPF {id} deletada com sucesso.')
        else:
            print(f'Nenhuma pessoa encontrada com CPF: {id}.')
    except SQLAlchemyError as e:
        db_session.rollback()
        print(f'Erro ao tentar deletar a pessoa: {e}')
    finally:
        db_session.close()


if __name__ == '__main__':
    while True:
        print('Menu')
        print('1 -criar pessoa')
        print('2 -listar pessoa')
        print('3 -atualizar pessoa')
        print('4 -deletar pessoa')
        print('5 -criar atividades')
        print('6 -listar atividades')
        print('7 -buscar atividade')
        print('8 -deletar atividade')
        print('9 -sair')
        escolha = input('Escolha: ')
        if escolha == '1':
            criar_pessoas()
        elif escolha == '2':
            listar_pessoas()
        elif escolha == '3':
            atualizar_pessoa()
        elif escolha == '4':
            deletar_pessoa()
        elif escolha == '5':
            criar_atividades()
        elif escolha == '6':
            listar_atividades()
        elif escolha == '7':
            buscar_atividade()
        elif escolha == '8':
            deletar_atividade()
        elif escolha == '9':
            break
#if __name__ == '__main__':
    #criar_pessoas()
    #criar_atividades()
    #listar_pessoas()
    #listar_atividades()
    #buscar_pessoa()
    #buscar_atividade()
    #atualizar_pessoa()
    #deletar_pessoa()
    #deletar_atividade()

