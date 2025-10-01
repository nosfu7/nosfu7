from flask import Flask [cite: 10]

app = Flask(__name__) [cite: 11]

@app.route('/') [cite: 12]
def home(): [cite: 13]
    return "Hello, hightech!!!!!!!!!" [cite: 14]

if __name__ == '__main__': [cite: 15]
    app.run(host='0.0.0.0', port=5000) [cite: 16, 17]
