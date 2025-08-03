from flask import Flask, jsonify
from flask_cors import CORS
from pyngrok import ngrok
import os

from dotenv import load_dotenv
load_dotenv()

# Load auth token securely (avoid hardcoding in production)
NGROK_AUTH_TOKEN = os.getenv("NGROK_AUTH_TOKEN", "your api key here")

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def health():
    return jsonify({'message': 'Application is running!'}),200

@app.route('/api/hello', methods=['GET'])
def hello():
    return jsonify({'message': 'Hello, welcome to Ngrok deployment!'})

if __name__ == '__main__':
    port = 7001
    os.environ['FLASK_ENV'] = 'development'

    # Connect Ngrok to expose the Flask app
    ngrok.set_auth_token(NGROK_AUTH_TOKEN)
    public_url = ngrok.connect(port)
    print(f"🚀 Your app is live at: {public_url}/api/hello\n")

    app.run(port=port)
