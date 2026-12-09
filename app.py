
from flask import Flask, jsonify

app = Flask(__name__)

transport = [
    {
        "number": "1",
        "start": "Nukus markazi",
        "end": "Temiryo'l vokzali",
        "time": "07:00 - 20:00"
    },
    {
        "number": "2",
        "start": "Markaziy bozor",
        "end": "Aeroport",
        "time": "08:00 - 19:00"
    },
    {
        "number": "3",
        "start": "Universitet",
        "end": "Nukus markazi",
        "time": "07:30 - 21:00"
    }
]

@app.route("/")
def home():
    return """
    <h1>Nukus Transport</h1>
    <p>Jamoat transporti harakat jadvali</p>
    <a href="/api/routes">Avtobus yo'nalishlari</a>
    """

@app.route("/api/routes")
def get_routes():
    return jsonify(transport)

if __name__ == "__main__":
    app.run(debug=True)
