async function generer() {
    const data = {
        longueur: parseInt(document.getElementById("longueur").value),
        minuscules: document.getElementById("minuscules").checked,
        majuscules: document.getElementById("majuscules").checked,
        chiffres: document.getElementById("chiffres").checked,
        speciaux: document.getElementById("speciaux").checked,
        nb_mots: parseInt(document.getElementById("nb_mots").value)
    };

    try {
        const response = await fetch("http://127.0.0.1:5000/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        const div = document.getElementById("resultat");

        if (result.error) {
            div.innerHTML = "❌ " + result.error;
        } else {
            div.innerHTML = result.mots_de_passe.join("<br>");
        }

    } catch (err) {
        document.getElementById("resultat").innerHTML = "❌ Impossible de contacter le serveur.";
    }
}