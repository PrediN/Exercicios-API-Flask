from flask import Flask, request, make_response, jsonify # Importando o flask para construir a API
from bd import carros, motos # Importando Base de Dados


# Esse módulo do Flask vai subir a nossa API localmente
# A variavel APP instancia a nossa aplicação
app = Flask('carros')

# Metodo 1: Visualizar dados com GET
# 1 - O que ele faZ?
# 2 - Onde ele vai fazer isso?

@app.route('/carros', methods=['GET'])
def get_carros():
    return carros

@app.route('/motos', methods=['GET'])
def get_motos():
    return motos

# Metodo 1.1 - Visualizar resgistros especificos por ID

@app.route('/carros/<int:id_param>', methods=['GET'])
def get_carros_especifico(id_param):
    for car in carros:
        if car.get("id") == id_param:
            return jsonify(car)

@app.route('/motos/<int:id_param>', methods=['GET'])
def get_motos_especifico(id_param):
    for moto in motos:
        if moto.get("id") == id_param:
            return jsonify(moto)
        

# Metodo 2 - Criar novos registros
# Verificar os dados que estáo passados na requisição e aramzenar no banco de dados

@app.route('/carros', methods=['POST'])
def criar_carro():
    car = request.json
    carros.append(car)
    return make_response(
        jsonify(
            mensagm = 'Carro cadastrado com sucesso!! ',
            carro = car
        )
    )

@app.route('/motos', methods=['POST'])
def criar_moto():
    bike = request.json
    carros.append(bike)
    return make_response(
        jsonify(
            mensagm = 'Moto cadastrada com sucesso!! ',
            moto = bike
        )
    )

# Metodo 3 - Deletar registros

@app.route('/carros/<int:id_param>', methods=['DELETE'])
def excloe_carro(id_param):
    for indice, car in enumerate(carros):
        if car.get("id") == id_param:
            del carros[indice]
            return jsonify(
                {'Mensagem' : 'Carro Excluido'}
            )

@app.route('/motos/<int:id_param>', methods=['DELETE'])
def excloe_moto(id_param):
    for indice, moto in enumerate(motos):
        if moto.get("id") == id_param:
            del motos[indice]
            return jsonify(
                {'Mensagem' : 'Carro Excluido'}
            )
        
# Metodo 4 - Editar registros

@app.route('/carros/<int:id_param>', methods=['PUT'])
def editar_carro(id_param):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(carros):
        if carro.get('id') == id_param:
            carros[indice].update(carro_alterado)
            return jsonify(
                carros[indice]
            )

@app.route('/motos/<int:id_param>', methods=['PUT'])
def editar_moto(id_param):
    moto_alterado = request.get_json()
    for indice, moto in enumerate(carros):
        if moto.get('id') == id_param:
            carros[indice].update(moto_alterado)
            return jsonify(
                motos[indice]
            )

app.run(port=5000, host='localhost', debug=True)