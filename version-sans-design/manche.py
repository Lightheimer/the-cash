from creation import creation_joueur, creation_bots
from maison import cerveau_house
from affichage import compte_a_rebours, animation, resultats

def jouer_manche():
	personne = creation_joueur()
	bots = creation_bots()
	joueurs = [personne] + bots
	print("1000 joueurs dans la manche")
	compte_a_rebours()
	sens, arret = cerveau_house(joueurs)
	animation(joueurs, sens, arret, personne)
	resultats(joueurs, sens, arret)

	if personne.gain > 0:
		print(f"Tu as gagné {personne.gain:.2f} € !")
	else:
		print("Tu as perdu ta mise.")
