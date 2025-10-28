from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"message": "OpenMandarin AI Backend Running!"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/api/tone/analyze', methods=['POST'])
def analyze_tone():
    return jsonify({
        'success': True,
        'data': {
            'detected_tone': 'Second Tone (Rising)',
            'confidence': 0.87,
            'pinyin': 'má',
            'character': '麻',
            'meaning': 'hemp',
            'feedback': 'Good rising tone! Practice making it more pronounced.'
        }
    })

@app.route('/api/translate', methods=['POST'])
def translate_text():
    data = request.get_json()
    english_text = data.get('text', 'Hello')
    
    translations = {
        'Hello': {'mandarin': '你好', 'pinyin': 'Nǐ hǎo', 'english': 'Hello'},
        'Thank you': {'mandarin': '谢谢', 'pinyin': 'Xièxiè', 'english': 'Thank you'},
        'Goodbye': {'mandarin': '再见', 'pinyin': 'Zàijiàn', 'english': 'Goodbye'}
    }
    
    translation = translations.get(english_text, {'mandarin': '未找到', 'pinyin': 'Wèi zhǎodào', 'english': english_text})
    
    return jsonify({
        'success': True,
        'translation': translation
    })

@app.route('/api/practice/words')
def get_practice_words():
    words = [
        {'pinyin': 'mā', 'character': '妈', 'meaning': 'mother', 'tone': 'First (High Flat)'},
        {'pinyin': 'má', 'character': '麻', 'meaning': 'hemp', 'tone': 'Second (Rising)'},
        {'pinyin': 'mǎ', 'character': '马', 'meaning': 'horse', 'tone': 'Third (Falling-Rising)'},
        {'pinyin': 'mà', 'character': '骂', 'meaning': 'scold', 'tone': 'Fourth (Falling)'}
    ]
    return jsonify({
        'success': True,
        'words': words
    })

if __name__ == '__main__':
    print("🎯 OpenMandarin AI Enhanced Server Starting...")
    app.run(host='0.0.0.0', port=5000, debug=True)
