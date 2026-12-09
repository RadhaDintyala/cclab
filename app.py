from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Cloud Computing Web Service on Replit!"
    })

@app.route('/info')
def info():
    return jsonify({
        "course": "Cloud Computing",
        "service": "Flask Web Service",
        "status": "Web service running successfully on Online Web Hosting!"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)