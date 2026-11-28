from creation import creation_joueur, creation_bots
from maison import cerveau_house
from affichage import compte_a_rebours, animation, resultats
# --- AMÉLIORATION DESIGN — FROM CLAUDE : couleurs des messages ---
from style import VERT, ROUGE, GRAS, GRIS, RESET, ecran_victoire, ecran_defaite

def jouer_manche():
	personne = creation_joueur()
	bots = creation_bots()
	joueurs = [personne] + bots
	print(f"\n   {GRIS}👥 {len(joueurs)} joueurs dans la manche{RESET}")
	compte_a_rebours()
	sens, arret = cerveau_house(joueurs)
	animation(joueurs, sens, arret, personne)
	resultats(joueurs, sens, arret)

	if personne.gain > 0:
		ecran_victoire(personne.nom, personne.gain)   # AMÉLIORATION DESIGN — FROM CLAUDE
	else:
		ecran_defaite(personne.nom)   # AMÉLIORATION DESIGN — FROM CLAUDE
