from flask import Flask, request, jsonify
from flask_cors import CORS  # <- ajouté
from password_generator import generer_mot_de_passe

app = Flask(__name__)
CORS(app)  # <- permet au frontend de faire des requêtes depuis un autre port/origine

# Route accueil
@app.route("/")
def home():
    return "<h1>Bienvenue sur le Générateur de Mot de Passe 🔐</h1><p>Utilisez l'API /generate pour générer vos mots de passe.</p>"

# Route générer mot de passe
@app.route("/generate", methods=["POST"])
def generate_password():
    data = request.json
    longueur = data.get("longueur")
    minuscules = data.get("minuscules", True)
    majuscules = data.get("majuscules", True)
    chiffres = data.get("chiffres", True)
    speciaux = data.get("speciaux", True)
    nb_mots = data.get("nb_mots", 1)

    if not any([minuscules, majuscules, chiffres, speciaux]):
        return jsonify({"error": "Au moins une catégorie de caractères doit être choisie"}), 400

    if longueur < sum([minuscules, majuscules, chiffres, speciaux]):
        return jsonify({"error": "Longueur trop courte pour le nombre de catégories"}), 400

    mots = [generer_mot_de_passe(longueur, minuscules, majuscules, chiffres, speciaux) for _ in range(nb_mots)]
    return jsonify({"mots_de_passe": mots})

if __name__ == "__main__":
    app.run(debug=True)