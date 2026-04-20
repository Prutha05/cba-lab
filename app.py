from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/sum')
def calculate_sum():
    a = int(request.args.get('a'))
    b = int(request.args.get('b'))
    return jsonify({"sum": a + b})

app.run(host='0.0.0.0', port=5000)