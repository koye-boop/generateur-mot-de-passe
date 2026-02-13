import string
import secrets

def generer_mot_de_passe(longueur, minuscules=True, majuscules=True, chiffres=True, speciaux=True):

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

    if not pool:
        raise ValueError("Au moins une catégorie doit être choisie.")

    if longueur < len(groupes):
        raise ValueError("Longueur trop courte.")

    mot_de_passe = [secrets.choice(groupe) for groupe in groupes]

    for _ in range(longueur - len(mot_de_passe)):
        mot_de_passe.append(secrets.choice(pool))

    secrets.SystemRandom().shuffle(mot_de_passe)

    return ''.join(mot_de_passe)