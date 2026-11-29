
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    """Display the SmartDesk homepage."""
    return """
    <h1>SmartDesk</h1>
    <h2>AI-Assisted IT Help Desk</h2>
    <p>SmartDesk is running successfully.</p>
    """


if __name__ == "__main__":
    app.run(debug=True)
