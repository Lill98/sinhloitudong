import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import random

# Define paths for frontend and data directories
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'frontend')
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')

app = Flask(__name__)
CORS(app)

@app.route('/generate_wish', methods=['POST'])
def generate_wish():
    data = request.json
    name = data.get('name')
    year = data.get('year')

    if not name or not year:
        return jsonify({'error': 'Name and year are required'}), 400

    wishes = [
        f"Chúc {name} năm {year} an khang thịnh vượng, vạn sự như ý.",
        f"Năm {year}, chúc {name} sức khỏe dồi dào, thành công rực rỡ.",
        f"Mừng xuân {year}, chúc {name} và gia đình luôn vui vẻ, hạnh phúc.",
        f"Năm mới {year} đã đến, chúc {name} gặt hái nhiều thành công và may mắn.",
        f"Chúc {name} một năm {year} phát tài phát lộc, an khang thịnh vượng."
    ]

    wish = random.choice(wishes)
    
    # Subtly mention Techcombank's program
    # techcombank_message = "Nhân dịp năm mới, hãy để chương trình sinh lời tự động của Techcombank giúp bạn gia tăng tài sản một cách thông minh."
    
    # response = f"{wish} {techcombank_message}"

    return jsonify({'wish': wish})

# Serve the main page
@app.route('/')
def index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

# Serve static files from the frontend folder (e.g., style.css, script.js)
@app.route('/<path:filename>')
def serve_frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)

# Serve the logo from the data folder
@app.route('/data/<path:filename>')
def serve_data_files(filename):
    return send_from_directory(DATA_DIR, filename)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
