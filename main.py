import os
from flask import Flask, send_from_directory

# カレントディレクトリを静的フォルダとして指定
app = Flask(__name__, static_folder='.')

@app.route('/')
def index():
    """トップページアクセス時に index.html を返す"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """cards.json などの静的ファイルを返す"""
    return send_from_directory('.', filename)

if __name__ == '__main__':
    # Cloud Run が指定する PORT（指定がない場合は8080）を取得して起動
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)