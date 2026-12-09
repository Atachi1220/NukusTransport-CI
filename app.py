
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
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <title>Nukus Transport</title>

        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                margin: 0;
                padding: 30px;
            }

            .container {
                max-width: 800px;
                margin: auto;
            }

            h1 {
                color: #1e3a8a;
            }

            input {
                width: 65%;
                padding: 12px;
                border: 1px solid #ccc;
                border-radius: 8px;
                font-size: 16px;
            }

            button {
                padding: 12px 20px;
                background: #2563eb;
                color: white;
                border: none;
                border-radius: 8px;
                cursor: pointer;
                font-size: 16px;
            }

            button:hover {
                background: #1d4ed8;
            }

            .card {
                background: white;
                padding: 18px;
                margin-top: 15px;
                border-radius: 10px;
                box-shadow: 0 2px 8px #ddd;
            }

            .card h3 {
                color: #1e40af;
            }

            #results {
                margin-top: 20px;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <h1>🚌 Nukus Transport</h1>

            <p>Jamoat transporti yo'nalishlarini qidiring</p>

            <input
                id="search"
                type="text"
                placeholder="Avtobus raqami yoki bekat nomi..."
            >

            <button onclick="searchBus()">Qidirish</button>

            <div id="results"></div>

        </div>

        <script>
            async function searchBus() {
                const searchValue = document
                    .getElementById("search")
                    .value.trim().toLowerCase();

                const results = document.getElementById("results");

                try {
                    const response = await fetch("/api/routes");
                    const buses = await response.json();

                    const found = buses.filter(bus =>
                        bus.number.toLowerCase().includes(searchValue) ||
                        bus.start.toLowerCase().includes(searchValue) ||
                        bus.end.toLowerCase().includes(searchValue)
                    );

                    results.innerHTML = "";

                    if (found.length === 0) {
                        results.innerHTML =
                            "<p>❌ Yo'nalish topilmadi.</p>";
                        return;
                    }

                    found.forEach(bus => {
                        results.innerHTML += `
                            <div class="card">
                                <h3>🚌 ${bus.number}-avtobus</h3>
                                <p>📍 ${bus.start} → ${bus.end}</p>
                                <p>🕒 ${bus.time}</p>
                            </div>
                        `;
                    });

                } catch (error) {
                    results.innerHTML =
                        "<p>Ma'lumotlarni yuklashda xatolik yuz berdi.</p>";
                }
            }

            document.getElementById("search").addEventListener(
                "input",
                searchBus
            );

            searchBus();
        </script>

    </body>
    </html>
    """


@app.route("/api/routes")
def get_routes():
    return jsonify(transport)


if __name__ == "__main__":
    app.run(debug=True)
