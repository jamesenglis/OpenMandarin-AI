from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({
        "message": "OpenMandarin AI Backend Running!", 
        "version": "2.0",
        "endpoints": [
            "/health",
            "/api/tone/analyze (POST)",
            "/api/translate (POST)", 
            "/api/practice/words"
        ]
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "OpenMandarin AI"})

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
            'feedback': 'Excellent rising tone! Practice maintaining the pitch.'
        }
    })

@app.route('/api/translate', methods=['POST'])
def translate_text():
    data = request.get_json()
    english_text = data.get('text', 'Hello')
    level = data.get('level', 'beginner')
    
    translations = {
        'Hello': {'mandarin': '你好', 'pinyin': 'Nǐ hǎo', 'english': 'Hello'},
        'Thank you': {'mandarin': '谢谢', 'pinyin': 'Xièxiè', 'english': 'Thank you'},
        'Goodbye': {'mandarin': '再见', 'pinyin': 'Zàijiàn', 'english': 'Goodbye'},
        'How are you': {'mandarin': '你好吗？', 'pinyin': 'Nǐ hǎo ma?', 'english': 'How are you?'},
        'I love learning Chinese': {'mandarin': '我喜欢学习中文', 'pinyin': 'Wǒ xǐhuān xuéxí zhōngwén', 'english': 'I love learning Chinese'}
    }
    
    translation = translations.get(english_text, {'mandarin': '未找到翻译', 'pinyin': 'Wèi zhǎodào fānyì', 'english': english_text})
    
    return jsonify({
        'success': True,
        'translation': translation,
        'level': level
    })

@app.route('/api/practice/words')
def get_practice_words():
    words = [
        {'pinyin': 'mā', 'character': '妈', 'meaning': 'mother', 'tone': 'First (High Flat)'},
        {'pinyin': 'má', 'character': '麻', 'meaning': 'hemp', 'tone': 'Second (Rising)'},
        {'pinyin': 'mǎ', 'character': '马', 'meaning': 'horse', 'tone': 'Third (Falling-Rising)'},
        {'pinyin': 'mà', 'character': '骂', 'meaning': 'scold', 'tone': 'Fourth (Falling)'},
        {'pinyin': 'shī', 'character': '师', 'meaning': 'teacher', 'tone': 'First (High Flat)'},
        {'pinyin': 'shí', 'character': '十', 'meaning': 'ten', 'tone': 'Second (Rising)'}
    ]
    return jsonify({
        'success': True,
        'words': words,
        'count': len(words)
    })

if __name__ == '__main__':
    print("🎯 OPENMANDARIN AI ENHANCED SERVER")
    print("📍 API: http://localhost:5000")
    print("🚀 All endpoints ready!")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5000, debug=True)
