import random
import config


def total_mises(joueurs):
    total = 0
    for joueur in joueurs:
        total = total + joueur.mise
    return total

def choisir_sens(joueurs):
    total_up = 0
    total_down = 0
    for joueur in joueurs:
        if joueur.sens == config.UP:
            total_up = total_up + joueur.mise
        else:
            total_down = total_down + joueur.mise
    if total_up < total_down:
        return config.UP
    else:
        return config.DOWN


def multiplicateur_max(joueurs, sens_gagnant, budget):
    gagnants = [joueur for joueur in joueurs if joueur.sens == sens_gagnant]
    if not gagnants:
        return 75
    gagnants = sorted(gagnants, key=lambda joueur: joueur.objectif)
    paiement = 0
    for joueur in gagnants:
        paiement += joueur.mise * joueur.objectif
        if paiement > budget:
            return joueur.objectif
    return 75

def point_arret(maximum):
    point = random.uniform(config.START_MULTIPLICATOR, maximum)
    return round(point, 2)

def cerveau_house(joueurs):
    total = total_mises(joueurs)
    budget = total * (1 - config.HOUSE_SHARE)   # 25 % des mises
    sens = choisir_sens(joueurs)
    maxi = multiplicateur_max(joueurs, sens, budget)
    arret = point_arret(maxi)
    return sens, arret

    

