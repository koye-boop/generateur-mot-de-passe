import string
import secrets

def demander_longueur():
    """Demande la longueur du mot de passe et valide la saisie"""
    while True:
        try:
            longueur = int(input("Entrez la longueur du mot de passe : "))
            if longueur <= 0:
                print("Erreur : la longueur doit être supérieure à 0. Réessayez.")
            else:
                return longueur
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide. Réessayez.")

def demander_choix(message):
    """Demande un choix oui/non et renvoie True/False"""
    while True:
        rep = input(message + " (oui/non) : ").strip().lower()
        if rep == "oui":
            return True
        elif rep == "non":
            return False
        else:
            print("Réponse invalide, veuillez écrire 'oui' ou 'non'.")

def generer_mot_de_passe(longueur, minuscules, majuscules, chiffres, speciaux):
    """Génère un mot de passe sécurisé"""
    # Définir les groupes
    groupes = []
    pool = ""

    if minuscules:
        groupes.append(string.ascii_lowercase)
        pool += string.ascii_lowercase
    if majuscules:
        groupes.append(string.ascii_uppercase)
        pool += string.ascii_uppercase
    if chiffres:
        groupes.append(string.digits)
        pool += string.digits
    if speciaux:
        groupes.append(string.punctuation)
        pool += string.punctuation

    # Vérifier qu'au moins une catégorie est sélectionnée
    if not pool:
        raise ValueError("Au moins une catégorie de caractères doit être choisie.")

    # Commencer le mot de passe avec au moins un caractère de chaque catégorie
    mot_de_passe = [secrets.choice(groupe) for groupe in groupes]

    # Compléter le reste du mot de passe
    caracteres_restants = longueur - len(mot_de_passe)
    for _ in range(caracteres_restants):
        mot_de_passe.append(secrets.choice(pool))

    # Mélanger les caractères
    secrets.SystemRandom().shuffle(mot_de_passe)

    # Convertir en chaîne
    return ''.join(mot_de_passe)

# --------------------------
# Programme principal
# --------------------------

print("=== Générateur de mot de passe sécurisé ===\n")

longueur = demander_longueur()
minuscules = demander_choix("Inclure des lettres minuscules")
majuscules = demander_choix("Inclure des lettres majuscules")
chiffres = demander_choix("Inclure des chiffres")
speciaux = demander_choix("Inclure des caractères spéciaux")

mot_de_passe_final = generer_mot_de_passe(longueur, minuscules, majuscules, chiffres, speciaux)

print("\nVotre mot de passe sécurisé est :", mot_de_passe_final)
