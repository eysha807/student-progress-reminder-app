from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/health')
def health():
    return {
        "status": "OK",
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

if __name__ == '__main__':
    app.run(debug=True)
