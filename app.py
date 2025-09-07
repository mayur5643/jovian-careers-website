from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    """Home page with company information and featured jobs"""
    return "hello world"

if __name__ == '__main__':
    # Configure for Replit environment
    app.run(host='0.0.0.0',debug=True)