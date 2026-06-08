from flask import Flask
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    # Get the variable and return it as a web response
    name = os.getenv("NAME")
    return f"Hello, the name is: {name}"

if __name__ == '__main__':
    app.run(debug=True)
