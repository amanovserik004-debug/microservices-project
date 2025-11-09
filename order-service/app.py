from flask import Flask, jsonify # pyright: ignore[reportMissingImports]

app = Flask(__name__)

@app.route('/orders')
def get_orders():
    return jsonify({"orders": ["Aigerim", "Nursultan", "Dana"]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
