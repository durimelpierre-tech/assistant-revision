import requests

def demander_ia(prompt):
    response = requests.post("http://localhost:11434/api/chat", json={
        "model": "gemma4:26b",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    })
    return response.json()["message"]["content"]

def assistant_revision():
    print("=== Assistant de révision ===")
    print("Colle ton cours ci-dessous puis appuie sur Entrée deux fois :\n")
    
    lignes = []
    while True:
        ligne = input()
        if ligne == "":
            break
        lignes.append(ligne)
    
    cours = "\n".join(lignes)
    
    print("\n⏳ Génération du résumé en cours...\n")
    resume = demander_ia(f"Résume ce cours de façon claire et concise :\n{cours}")
    print("📝 RÉSUMÉ :\n", resume)
    
    print("\n⏳ Génération des questions...\n")
    questions = demander_ia(f"Génère 5 questions de révision basées sur ce cours :\n{cours}")
    print("❓ QUESTIONS DE RÉVISION :\n", questions)

assistant_revision()