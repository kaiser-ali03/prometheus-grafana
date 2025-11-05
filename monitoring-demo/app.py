from flask import Flask
from prometheus_client import Counter, generate_latest

app = Flask(__name__)
#Metrics counter:
REQUEST_COUNT = Counter('http_requests_total', 'Totaol HTTP requests')

#creating route
@app.route("/")
def hello():
    REQUEST_COUNT.inc() #this will increase count with every request
    return "hello from python app"

@app.route('/metrics')  
def metrics():
    return generate_latest(),200, {'Content-Type':'text/plain'}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port = 5000)
    

