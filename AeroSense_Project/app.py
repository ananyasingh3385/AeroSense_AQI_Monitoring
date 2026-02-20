from flask import Flask, request, render_template_string
from src.prediction import predict_aqi

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AeroSense AQI Predictor</title>
</head>
<body style="font-family: Arial; text-align:center;">
    <h2>🌫️ AeroSense AQI Predictor</h2>

    <form method="post">
        <input type="number" step="any" name="temp" placeholder="Temperature (°C)" required><br><br>
        <input type="number" step="any" name="hum" placeholder="Humidity (%)" required><br><br>
        <input type="number" step="any" name="pres" placeholder="Pressure (hPa)" required><br><br>
        <button type="submit">Predict AQI</button>
    </form>

    {% if result %}
        <h3 style="color:{{ color }};">
            AQI: {{ result }} <br>
            Status: {{ status }}
        </h3>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = status = color = None

    if request.method == "POST":
        temp = float(request.form["temp"])
        hum = float(request.form["hum"])
        pres = float(request.form["pres"])

        aqi, status, color_name = predict_aqi(temp, hum, pres)

        color = {
            "GREEN": "green",
            "YELLOW": "orange",
            "RED": "red"
        }[color_name]

        result = round(aqi, 2)

    return render_template_string(
        HTML, result=result, status=status, color=color
    )

if __name__ == "__main__":
    app.run(debug=True)

