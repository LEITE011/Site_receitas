from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError

from models import local_secao, receita, ingrediente
from sqlalchemy import select




app = Flask(__name__)
app.config['SECRET_KEY'] = '567'

@app.route('/')
def home():
    return redirect('/home')



@app.route('/home')
def receita():
    return render_template('receitas.html')

@app.route('/home1')
def receita1():
    return render_template('receitas_1.html')

@app.route('/home2')
def receita2():
    return render_template('receitas_2.html')

@app.route('/criar_receitas', methods=['GET', 'POST'])
def post_receitas():
    if request.method == 'POST':
        if not request.form['form_titulo']:
            flash("preencha o nome", "error")
        if not request.form['form_descricao']:
            flash("preencha a descriçao da receita", "error")
        if not request.form['form_tempo_preparo_min']:
            flash("preencha o tempo de preparo", "error")
        if not request.form['form_dificuldade']:
            flash("preencha quala dificuldade", "error")
        if not request.form['form_custo']:
            flash("preencha o custo da receita", "error")
        form_receita = receita(titulo=request.form['form_titulo'], descricao=request.form['form_descricao'], tempo_preparo_min=request.form['form_tempo_preparo_min'], dificuldade=request.form['form_dificuldade'], custo=request.form['form_custo'])
        db_session = local_secao()
        try:
            db_session.add(form_receita)
            db_session.commit()
            flash("receita criada com sucesso", "success")
            return redirect(url_for('get_receita'))
        except SQLAlchemyError as e:
            print(f'Erro ao consultar receita: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    return render_template('receitas_1.html')

@app.route('/criar_ingrediente', methods=['GET', 'POST'])
def post_ingrediente():
    if request.method == 'POST':
        if not request.form['form_nome']:
            flash("preencha o nome", "error")
        if not request.form['form_unidade_base']:
            flash("preencha a unidade utilizada", "error")
        form_ingrediente = ingrediente(nome=request.form['form_nome'], unidade_base=request.form['form_unidade_base'])
        db_session = local_secao()
        try:
            db_session.add(form_ingrediente)
            db_session.commit()
            flash("ingredientes adicionados com sucesso", "success")
            return redirect(url_for('get_ingrediente'))
        except SQLAlchemyError as e:
            print(f'Erro ao adicionar ingrediente: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    return render_template('receitas_2.html')

if __name__ == '__main__':
    app.run(debug=True)
