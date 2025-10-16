import random
import time
from flask import Flask, Response

# Importa o exporter do Prometheus
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Inicializa o coletor de métricas na nossa aplicação Flask
metrics = PrometheusMetrics(app)

# Métricas default já são registradas (latência, requisições por status, etc.)
# Podemos também registrar métricas customizadas.
info_metric = metrics.info('app_info', 'Application info', version='1.0.3')

@app.route('/')
def main():
    # Simula um tempo de processamento (latência)
    time.sleep(random.random() * 0.5) 
    return "<h1>Bem-vindo ao Sistema Distribuído!</h1><p>Acesse /metrics para ver as métricas do Prometheus.</p><p>Acesse /error para simular um erro.</p>"

@app.route('/error')
def error():
    # Simula um erro que irá gerar uma resposta HTTP 500
    try:
        1 / 0
    except Exception:
        # O exporter irá capturar automaticamente o status 500
        return "Erro interno do servidor", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=4000)