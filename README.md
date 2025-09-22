# AI 기반 피싱 이메일 탐지기 (AI-Powered Phishing Email Detector)

## 프로젝트 개요 (Project Overview)

본 프로젝트는 딥러닝 모델을 활용하여 이메일 본문 내용을 분석하고, 해당 이메일이 피싱(Phishing) 메일인지 정상 메일인지 판별하는 서비스입니다. 자연어 처리(NLP) 기술을 적용하여 텍스트의 특징을 학습하고, 이를 통해 사용자를 잠재적인 위협으로부터 보호하는 것을 목표로 합니다.

개발 과정 전반에 걸쳐 Gemini CLI와 같은 LLM 어시스턴트를 활용하여 아이디어 구상, 코드 생성, 디버깅, 문서 작성을 자동화하고 개발 생산성을 극대화하는 '바이브 코딩'을 실현했습니다.

- **주요 기술 스택 (Tech Stack):**

    - Language: Python
    - Framework: Flask
    - Deep Learning: TensorFlow / Keras
    - UI: HTML, Tailwind CSS, JavaScript
- **개발 도구 (Development Tool):**

    - Gemini CLI / Cursor

## 실행 방법 (How to Run)

1. **저장소 복제 (Clone Repository)**

        git clone [https://github.com/alivemarin/phishing-detector.git](https://github.com/alivemarin/phishing-detector.git)cd phishing-detector
2. **가상 환경 생성 및 활성화 (Create & Activate Virtual Environment)**

        python -m venv venvsource venv/bin/activate # On Windows, use `venv\Scripts\activate`
3. **필요 라이브러리 설치 (Install Dependencies)**

        pip install -r requirements.txt
4. **모델 학습 (Train the Model)**

        python train_model.py
5. **웹 애플리케이션 실행 (Run Web Application)**

        flask run
6. 웹 브라우저에서 `http://127.0.0.1:5000`으로 접속합니다.
