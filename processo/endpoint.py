from flask import Flask, jsonify
from scraper import scrape_bianca_home

app = Flask(__name__)

@app.route('/bianca-home')

def bianca_home():
    data = scrape_bianca_home()
    if data:
        return jsonify(data), 200
    else:
        return jsonify({'error': 'Falha ao acessar a home do site Bianca'}), 500

if __name__ == '__main__':
    app.run(debug=True)
