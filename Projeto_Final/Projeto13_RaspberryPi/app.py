from flask import Flask, render_template, jsonify
from sensor_bme280 import read_sensor
from system_monitor import get_system_metrics
from datetime import datetime

app = Flask(__name__)


@app.route('/health')
def health():
    return jsonify({'status': 'ok'})


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/reading')
def reading():
    data = read_sensor()
    data['timestamp'] = datetime.utcnow().isoformat() + 'Z'
    return jsonify(data)


@app.route('/system')
def system():
    data = get_system_metrics()
    data['timestamp'] = datetime.utcnow().isoformat() + 'Z'
    return jsonify(data)


if __name__ == '__main__':
    print('Iniciando servidor Flask em http://0.0.0.0:5000')
    try:
        app.run(host='0.0.0.0', port=5000, debug=True)
    except Exception as e:
        print('Erro ao iniciar Flask:', e)
