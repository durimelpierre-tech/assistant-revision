from flask import Flask, request, jsonify, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Assistant de révision IA</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #f0f2f5; display: flex; justify-content: center; padding: 40px 20px; }
        .container { background: white; border-radius: 16px; padding: 40px; max-width: 800px; width: 100%; box-shadow: 0 4px 20px rgba(0,0,0,0.1); }
        h1 { color: #2d3748; margin-bottom: 8px; }
        p.subtitle { color: #718096; margin-bottom: 30px; }
        textarea { width: 100%; height: 200px; padding: 16px; border: 2px solid #e2e8f0; border-radius: 10px; font-size: 15px; resize: vertical; outline: none; }
        textarea:focus { border-color: #667eea; }
        button { margin-top: 16px; width: 100%; padding: 14px; background: #667eea; color: white; border: none; border-radius: 10px; font-size: 16px; cursor: pointer; }
        button:hover { background: #5a67d8; }
        button:disabled { background: #a0aec0; cursor: not-allowed; }
        .result { margin-top: 30px; display: none; }
        .card { background: #f7fafc; border-left: 4px solid #667eea; border-radius: 8px; padding: 20px; margin-bottom: 20px; }
        .card h2 { color: #2d3748; margin-bottom: 12px; font-size: 18px; }
        .card p { color: #4a5568; line-height: 1.7; white-space: pre-wrap; }
        .loader { text-align: center; color: #667eea; margin-top: 20px; font-size: 15px; display: none; }
    </style>
</head>
<body>
    <div class="container">
        <h1>📚 Assistant de révision IA</h1>
        <p class="subtitle">Colle ton cours ci-dessous et l'IA génère un résumé et des questions de révision.</p>

        <textarea id="cours" placeholder="Colle ton cours ici..."></textarea>
        <button id="btn" onclick="analyser()">✨ Analyser le cours</button>

        <div class="loader" id="loader">⏳ L'IA analyse ton cours, patiente quelques secondes...</div>

        <div class="result" id="result">
            <div class="card">
                <h2>📝 Résumé</h2>
                <p id="resume"></p>
            </div>
            <div class="card">
                <h2>❓ Questions de révision</h2>
                <p id="questions"></p>
            </div>
        </div>
    </div>

    <script>
        async function analyser() {
            const cours = document.getElementById("cours").value.trim();
            if (!cours) { alert("Colle d'abord ton cours !"); return; }

            document.getElementById("btn").disabled = true;
            document.getElementById("loader").style.display = "block";
            document.getElementById("result").style.display = "none";

            const response = await fetch("/analyser", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ cours })
            });

            const data = await response.json();

            document.getElementById("resume").textContent = data.resume;
            document.getElementById("questions").textContent = data.questions;
            document.getElementById("result").style.display = "block";
            document.getElementById("loader").style.display = "none";
            document.getElementById("btn").disabled = false;
        }
    </script>
</body>
</html>
"""

def demander_ia(prompt):
    response = requests.post("http://localhost:11434/api/chat", json={
        "model": "gemma4:26b",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    })
    return response.json()["message"]["content"]

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/analyser", methods=["POST"])
def analyser():
    cours = request.json.get("cours", "")
    resume = demander_ia(f"Résume ce cours de façon claire et concise :\n{cours}")
    questions = demander_ia(f"Génère 5 questions de révision basées sur ce cours :\n{cours}")
    return jsonify({"resume": resume, "questions": questions})

if __name__ == "__main__":
    app.run(debug=True)