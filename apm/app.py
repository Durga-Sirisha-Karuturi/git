# app.py
from flask import Flask
import elasticapm
from elasticapm.contrib.flask import ElasticAPM

app = Flask(__name__)

# Elastic APM config
app.config['ELASTIC_APM'] = {
    'SERVICE_NAME': 'my-k8s-app',
    'SERVER_URL': 'http://10.0.1.10:30604',
    'ENVIRONMENT': 'production',
}

apm = ElasticAPM(app)

@app.route("/")
def hello():
    return "Hello from Flask with APM!"

@app.route("/error")
def error():
    raise Exception("This is a test error!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

