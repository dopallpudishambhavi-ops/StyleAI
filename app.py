from flask import Flask, render_template, request, jsonify
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

LLM_API_KEY = os.getenv("LLM_API_KEY")
IMAGE_API_KEY = os.getenv("IMAGE_API_KEY")

def generate_recommendation(data):
    prompt = f"""
    Generate a fashion recommendation for:
    Age: {data['age']}
    Gender: {data['gender']}
    Occasion: {data['occasion']}
    Style: {data['style']}
    Season: {data['season']}
    Budget: {data['budget']}

    Provide:
    1. Complete outfit description
    2. Color palette
    3. Accessories
    4. Short explanation
    """

    # Example Groq/OpenAI style request
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {LLM_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
    )

    return response.json()['choices'][0]['message']['content']


def generate_image(description):
    image_prompt = f"Fashion outfit: {description}, high quality, studio lighting"

    response = requests.post(
        "https://api.openai.com/v1/images/generations",
        headers={
            "Authorization": f"Bearer {IMAGE_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "gpt-image-1",
            "prompt": image_prompt,
            "size": "512x512"
        }
    )

    return response.json()["data"][0]["url"]
@app.route("/")
def home():
    return render_template("template.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.json

    recommendation = generate_recommendation(data)
    image_url = generate_image(recommendation)

    return jsonify({
        "recommendation": recommendation,
        "image": image_url
    })


if __name__ == "__main__":
    app.run(debug=True)