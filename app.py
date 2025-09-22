from flask import Flask, request, jsonify, render_template
import numpy as np
import json
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.preprocessing.text import tokenizer_from_json

app = Flask(__name__)

# 모델과 토크나이저 로드
try:
    print("Loading model and tokenizer...")
    model = load_model('phishing_detector_model.h5')
    # 파일을 JSON 객체로 읽는 대신, 문자열로 바로 읽도록 수정
    with open('tokenizer.json', 'r', encoding='utf-8') as f:
        data = f.read()
        tokenizer = tokenizer_from_json(data)
    print("Model and tokenizer loaded successfully.")
except Exception as e:
    print(f"Error loading model or tokenizer: {e}")
    model = None
    tokenizer = None
    
# 상수 정의
MAX_LEN = 100

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model or not tokenizer:
        return jsonify({'error': 'Model or tokenizer is not loaded properly.'}), 500

    data = request.get_json()
    if 'email_text' not in data:
        return jsonify({'error': 'Missing email_text field'}), 400
        
    email_text = data['email_text']
    
    # 텍스트 전처리
    sequence = tokenizer.texts_to_sequences([email_text])
    padded_sequence = pad_sequences(sequence, maxlen=MAX_LEN, padding='post', truncating='post')
    
    # 예측
    prediction = model.predict(padded_sequence)
    
    # 결과 반환
    is_phishing = prediction[0][0] > 0.5
    
    return jsonify({
        'prediction': 'phishing' if is_phishing else 'safe',
        'confidence': float(prediction[0][0])
    })

if __name__ == '__main__':
    app.run(debug=True)

