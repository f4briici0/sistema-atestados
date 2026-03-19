from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json
import os
import base64
import uuid

app = Flask(__name__)
CORS(app)

DB_FILE = 'C:\\Users\\string\\Desktop\\sistemas\\SISTEMAS\\ATESTADOS\\WEB\\database.json'
UPLOAD_FOLDER = 'C:\\Users\\string\\Desktop\\sistemas\\SISTEMAS\\ATESTADOS\\WEB\\uploads\\'

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def load_db():
    if not os.path.exists(DB_FILE): return []
    with open(DB_FILE, 'r', encoding='utf-8') as f: return json.load(f)

def save_db(data):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

@app.route('/uploads/<path:filename>')
def serve_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify(load_db())

@app.route('/api/data', methods=['POST'])
def update_data():
    data = request.json
    for user in data:
        for at in user.get('atestados', []):
            # Agora iteramos sobre a lista de arquivos do atestado
            for arq in at.get('arquivos', []):
                if arq.get('data') and arq['data'].startswith('data:'):
                    try:
                        header, encoded = arq['data'].split(",", 1)
                        ext = arq['nome'].split(".")[-1]
                        unique_name = f"{uuid.uuid4()}.{ext}"
                        
                        with open(os.path.join(UPLOAD_FOLDER, unique_name), "wb") as f:
                            f.write(base64.b64decode(encoded))
                        
                        # Substitui o Base64 pela URL estática
                        arq['data'] = f"http://127.0.0.1:5002/uploads/{unique_name}"
                    except Exception as e:
                        print(f"Erro no upload: {e}")
    save_db(data)
    return jsonify({"message": "Sincronizado!"}), 200

@app.route('/api/delete-file', methods=['POST'])
def delete_physical_file():
    data = request.json
    file_url = data.get('file_url')
    
    if not file_url:
        return jsonify({"error": "URL não fornecida"}), 400

    try:
        # Extrai apenas o nome do arquivo da URL (ex: de http://.../uploads/xyz.pdf para xyz.pdf)
        filename = file_url.split('/')[-1]
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        
        if os.path.exists(file_path):
            os.remove(file_path)
            return jsonify({"message": "Arquivo físico deletado"}), 200
        else:
            return jsonify({"error": "Arquivo não encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5002)