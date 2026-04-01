from flask import Flask, render_template, request
import nltk
import requests
import base64
from io import BytesIO
from PIL import Image

app = Flask(__name__)

nltk.download('punkt')
HF_API_KEY = "YOUR_HF_API_KEY_HERE" # <--- Isse khali karke "" kar dein

def enhance_prompt(sentence):
    API_URL = "https://router.huggingface.co/hf-inference/models/mistralai/Mistral-7B-Instruct-v0.1"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    prompt = f"[INST] Convert this: '{sentence}' into a cinematic 8k photorealistic image prompt. Keep it short. [/INST]"
    response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
    return response.json()[0]['generated_text'].split("[/INST]")[-1].strip() if response.status_code == 200 else sentence

def generate_image_base64(prompt):
    API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
    if response.status_code == 200:
        # Convert image to Base64 string for HTML
        buffered = BytesIO(response.content)
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        return img_str
    return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    text = request.form['story']
    sentences = nltk.sent_tokenize(text)
    storyboard = []

    for sent in sentences:
        p = enhance_prompt(sent)
        img_data = generate_image_base64(p)
        storyboard.append({'text': sent, 'image': img_data})

    return render_template('result.html', storyboard=storyboard)

if __name__ == '__main__':
    app.run(debug=True)