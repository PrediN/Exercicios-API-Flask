from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuração do banco MySQL
# Substitua 'usuario', 'senha' e 'meubanco' pelos dados do seu MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://root:senai%40134@localhost/CD_PrimeriaAula"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo Carro
class Carro(db.Model):
    __tablename__ = "carros"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    marca = db.Column(db.String(50), nullable=False)
    modelo = db.Column(db.String(50), nullable=False)
    ano = db.Column(db.Integer, nullable=False)
    cor = db.Column(db.String(30), nullable=False)
    quantidade_vendas = db.Column(db.Integer, nullable=False, default=0)
    valor = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "marca": self.marca,
            "modelo": self.modelo,
            "ano": self.ano,
            "cor": self.cor,
            "quantidade_vendas": self.quantidade_vendas,
            "valor": self.valor
        }

# Criar tabelas no banco (se não existirem)
with app.app_context():
    db.create_all()

# Rotas da API

@app.route("/carros", methods=["POST"])
def criar_carro():
    data = request.json
    carro = Carro(
        marca=data["marca"],
        modelo=data["modelo"],
        ano=data["ano"],
        cor=data["cor"],
        quantidade_vendas=data.get("quantidade_vendas", 0),
        valor=data["valor"]
    )
    db.session.add(carro)
    db.session.commit()
    return jsonify(carro.to_dict()), 201

@app.route("/carros", methods=["GET"])
def listar_carros():
    carros = Carro.query.all()
    return jsonify([c.to_dict() for c in carros])

@app.route("/carros/<int:id>", methods=["GET"])
def buscar_carro(id):
    carro = Carro.query.get_or_404(id)
    return jsonify(carro.to_dict())

@app.route("/carros/<int:id>", methods=["PUT"])
def atualizar_carro(id):
    carro = Carro.query.get_or_404(id)
    data = request.json

    carro.marca = data.get("marca", carro.marca)
    carro.modelo = data.get("modelo", carro.modelo)
    carro.ano = data.get("ano", carro.ano)
    carro.cor = data.get("cor", carro.cor)
    carro.quantidade_vendas = data.get("quantidade_vendas", carro.quantidade_vendas)
    carro.valor = data.get("valor", carro.valor)

    db.session.commit()
    return jsonify(carro.to_dict())

@app.route("/carros/<int:id>", methods=["DELETE"])
def deletar_carro(id):
    carro = Carro.query.get_or_404(id)
    db.session.delete(carro)
    db.session.commit()
    return jsonify({"message": "Carro deletado com sucesso!"})

if __name__ == "__main__":
    app.run(debug=True)
