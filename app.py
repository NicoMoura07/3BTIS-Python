from dbm import error

from flask import Flask, render_template, request, redirect, url_for
from db import db
from models import Contacto

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bdados.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


@app.route('/')
def home():
    contactos = db.session.query(Contacto).all()
    return render_template('home.html', contactos=contactos)


@app.route('/registar', methods=['GET', 'POST'])
def registar():
    if request.method == 'POST':
        nome = (request.form.get('nomeForm') or '').strip()
        telefone = (request.form.get('telefoneForm', type=int))

        if not nome or telefone is None:
            return render_template('registar.html', error='Preenche ambos os campos corretamente')

        novo_contacto = Contacto(nome=nome, telefone=telefone)
        db.session.add(novo_contacto)
        db.session.commit()
        return redirect(url_for('home'))

    return render_template('registar.html')


@app.route("/apagar/<int:id>")
def apagar(id):
    contacto = db.session.query(Contacto).filter_by(id=id).first()
    db.session.delete(contacto)
    db.session.commit()
    return redirect(url_for('home'))

@app.route("/editar/<id>", methods=['GET', 'POST'])
def editar(id):
    contacto = db.session.query(Contacto).filter_by(id=id).first()
    if request.method == 'GET':
        return render_template("editar_contacto.html", contacto=contacto)
    elif request.method == 'POST':
        nome = request.form.get('nomeForm')
        telefone = request.form.get('telefoneForm', type=int)

        contacto.nome = nome
        contacto.telefone = telefone
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('editar_contacto.html', contacto=contacto)



if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
