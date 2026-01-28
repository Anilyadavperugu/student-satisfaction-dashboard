from flask import Flask, jsonify, request, render_template_string
import pandas as pd

app = Flask(__name__)

# Load & clean data
df = pd.read_csv("../data/student_satisfaction.csv")
df['satisfaction_score'] = df['satisfaction_score'].fillna(df['satisfaction_score'].mean())

# ---------- FRONTEND (Dashboard) ----------
@app.route("/")
def dashboard():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <title>Student Satisfaction Dashboard</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
</head>
<body>

<h2>Student Satisfaction Dashboard</h2>

<label>Select Facility:</label>
<select id="facility" onchange="loadData()">
    <option value="">All</option>
    <option value="Library">Library</option>
    <option value="Cafeteria">Cafeteria</option>
    <option value="Sports Center">Sports Center</option>
</select>

<br><br>
<canvas id="chart" width="600" height="300"></canvas>

<script>
let chart;

function loadData() {
    let facility = document.getElementById("facility").value;
    let url = "/data";
    if (facility) url += "?facility=" + facility;

    fetch(url)
        .then(res => res.json())
        .then(data => {
            let labels = data.map(d => d.student_id);
            let scores = data.map(d => d.satisfaction_score);

            if (chart) chart.destroy();

            chart = new Chart(document.getElementById("chart"), {
                type: "bar",
                data: {
                    labels: labels,
                    datasets: [{
                        label: "Satisfaction Score",
                        data: scores
                    }]
                }
            });
        });
}

loadData();
</script>

</body>
</html>
""")

# ---------- API ----------
@app.route("/data")
def data():
    facility = request.args.get("facility")
    if facility:
        filtered = df[df["facility"] == facility]
        return jsonify(filtered.to_dict(orient="records"))
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)
