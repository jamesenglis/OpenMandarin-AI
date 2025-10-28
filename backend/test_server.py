from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 OpenMandarin AI is LIVE!"

if __name__ == '__main__':
    print("STARTING SERVER...")
    app.run(host='0.0.0.0', port=5000, debug=True)
