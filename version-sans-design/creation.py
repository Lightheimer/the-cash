import random
import config 
from joueur  import Joueur

# =====================================================================
#  AIDE DE CLAUDE (début) : gestion des erreurs de saisie
#  (fonction demander_nombre + boucles de vérification du nom et du sens)
# =====================================================================
def demander_nombre(message, minimum, maximum=None):
    # Redemande tant que la saisie n'est pas un nombre valide
    while True:
        saisie = input(message).replace(",", ".")   # accepte 2,5 comme 2.5
        try:
            nombre = float(saisie)
        except ValueError:
            print("Erreur : tape un nombre.")
            continue
        if nombre < minimum:
            print(f"Erreur : le minimum est {minimum}.")
        elif maximum is not None and nombre > maximum:
            print(f"Erreur : le maximum est {maximum}.")
        else:
            return nombre


def creation_joueur():
    nom = input("Veuillez donner votre nom: ").strip()
    while nom == "":
        print("Erreur : le nom ne peut pas être vide.")
        nom = input("Veuillez donner votre nom: ").strip()

    mise = demander_nombre("Veuillez donner votre mise: ", config.MIN_BET, 100000)

    sens = input("Veuillez donner votre sens (1 pour UP, 0 pour DOWN): ").strip()
    while sens not in ("0", "1"):
        print("Erreur : tape 1 (Hausse) ou 0 (Baisse).")
        sens = input("Veuillez donner votre sens (1 pour UP, 0 pour DOWN): ").strip()
    sens = int(sens)

    objectif = demander_nombre("Veuillez donner votre objectif (ex: 2.5): ", config.START_MULTIPLICATOR)

    joueur = Joueur(nom, mise, sens, objectif)
    return joueur
# =====================================================================
#  AIDE DE CLAUDE (fin)
# =====================================================================

def creation_bots():
    bots = []
    for i in range(999):
        nom = f"Bot_{i}"
        mise = random.randint(config.MIN_BET, config.MAX_BET)
        sens = random.choice([config.UP, config.DOWN])
        objectif = round(random.uniform(config.START_MULTIPLICATOR, 3.0), 2)
        bot = Joueur(nom, mise, sens, objectif)
        bots.append(bot)
    return bots

if __name__ == "__main__":
    joueur = creation_joueur()
    bots = creation_bots()
    print(joueur.afficher())
    for bot in bots:
        print(bot.afficher())