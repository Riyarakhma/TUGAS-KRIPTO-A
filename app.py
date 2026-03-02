from flask import Flask, render_template, request, jsonify
from ciphers import (
    vigenere_encrypt, vigenere_decrypt,
    affine_encrypt, affine_decrypt,
    playfair_encrypt, playfair_decrypt,
    hill_encrypt, hill_decrypt,
    enigma_process
)

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/vigenere', methods=['POST'])
def api_vigenere():
    data = request.json
    try:
        if data['mode'] == 'encrypt':
            result = vigenere_encrypt(data['text'], data['key'])
        else:
            result = vigenere_decrypt(data['text'], data['key'])
        return jsonify({'result': result, 'status': 'ok'})
    except Exception as e:
        return jsonify({'result': '', 'status': 'error', 'message': str(e)})

@app.route('/api/affine', methods=['POST'])
def api_affine():
    data = request.json
    try:
        a, b = int(data['a']), int(data['b'])
        if data['mode'] == 'encrypt':
            result = affine_encrypt(data['text'], a, b)
        else:
            result = affine_decrypt(data['text'], a, b)
        return jsonify({'result': result, 'status': 'ok'})
    except Exception as e:
        return jsonify({'result': '', 'status': 'error', 'message': str(e)})

@app.route('/api/playfair', methods=['POST'])
def api_playfair():
    data = request.json
    try:
        if data['mode'] == 'encrypt':
            result = playfair_encrypt(data['text'], data['key'])
        else:
            result = playfair_decrypt(data['text'], data['key'])
        return jsonify({'result': result, 'status': 'ok'})
    except Exception as e:
        return jsonify({'result': '', 'status': 'error', 'message': str(e)})

@app.route('/api/hill', methods=['POST'])
def api_hill():
    data = request.json
    try:
        if data['mode'] == 'encrypt':
            result = hill_encrypt(data['text'], data['matrix'])
        else:
            result = hill_decrypt(data['text'], data['matrix'])
        return jsonify({'result': result, 'status': 'ok'})
    except Exception as e:
        return jsonify({'result': '', 'status': 'error', 'message': str(e)})

@app.route('/api/enigma', methods=['POST'])
def api_enigma():
    data = request.json
    try:
        result = enigma_process(
            data['text'], data['rotors'],
            data['positions'], data['plugboard']
        )
        return jsonify({'result': result, 'status': 'ok'})
    except Exception as e:
        return jsonify({'result': '', 'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)