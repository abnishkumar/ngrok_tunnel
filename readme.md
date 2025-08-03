# 🔗 Ngrok Tunnel Setup for Python Application

This guide helps you set up a secure tunnel to your local Python application using Ngrok. Follow these simple steps to get your app live and accessible over the internet.

🚀 Steps to Get Started
1. Create a Ngrok Account
Visit https://ngrok.com and sign up for a free account.

2. Set Up Multi-Factor Authentication (MFA)
After signing in, follow the instructions to enable multi-factor authentication for added security.


3. Create a .env File
Copy your Ngrok Auth Token from the Ngrok dashboard.
![alt text](image.png)

Create a .env file in your project root and paste the following line:
NGROK_AUTH_TOKEN=<your api key is here>

4. Set Up Python Virtual Environment
Run the following commands in your terminal:
# Create virtual environment
python -m venv .venv

# Activate the environment
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run python application - python app.py

🌐 Your Application is Live!

- Ngrok dashboard like this:

 ![alt text](image-1.png)

- click on Endpoint and then click on "Visit Site" link
 ![alt text](image-2.png)

✅ Application is Running
 If everything is set up correctly, you should see your application running:
 ![alt text](image-3.png)

📄 Notes
1. Make sure your .env file is not committed to version control.

2. Use ngrok http <port> if you're not using a framework that auto-starts Ngrok.

3. Appliction should be up and running in your local machine.

📖 Want to try it yourself? Check out the official docs: [ngrok.com/docs](https://ngrok.com/docs)
![alt text](image-5.png)