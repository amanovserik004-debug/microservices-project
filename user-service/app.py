from flask import Flask, jsonify # pyright: ignore[reportMissingImports]

app = Flask(__name__)

@app.route('/users')
def get_users():
    return jsonify({"users": ["Aigerim", "Nursultan", "Dana"]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
