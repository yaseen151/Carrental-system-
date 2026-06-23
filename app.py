from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Car Rental System</h1>
    <p>Welcome to my website</p>
    """

app.run(host="0.0.0.0", port=5000)
