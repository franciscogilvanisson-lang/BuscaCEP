from flask import Flask, jsonify
from flask_cors import CORS
import requests


app = Flask(__name__)
CORS(app)


@app.route('/cep/<cep>', methods=['GET'])
def buscar_cep(cep):
    # Limpa possíveis traços
    cep = cep.replace('-', '')
    
    # Consulta ViaCEP
    url = f'https://viacep.com.br/ws/{cep}/json/'
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        if 'erro' in data:
            return jsonify({'erro': 'CEP não encontrado'}), 404
        return jsonify(data)
    else:
        return jsonify({'erro': 'Erro ao consultar ViaCEP'}), 500

if __name__ == '__main__':
    app.run(debug=True)