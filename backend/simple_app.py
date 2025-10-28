from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return jsonify({"message": "🎉 OpenMandarin AI is working!"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "version": "1.0.0"})

@app.route('/api/test')
def test():
    return jsonify({"data": "API endpoint working"})

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 STARTING OPENMANDARIN AI BACKEND")
    print("📍 Access at: http://localhost:5000")
    print("🔧 Debug mode: ON")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
