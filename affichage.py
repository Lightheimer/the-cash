import time
import random
import config
# --- AMÉLIORATION DESIGN — FROM CLAUDE : import des outils visuels ---
from style import (VERT, ROUGE, JAUNE, CYAN, GRIS, BLANC, GRAS, RESET, FOND_ROUGE,
                   REMONTER, EFFACER_LIGNE, CRASH, GROS_CHIFFRES,
                   titre, ligne, ecrire, machine_a_ecrire, explosion)
# --- fin ---


def compte_a_rebours():
	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (début)
	#  Compte à rebours en gros chiffres qui se remplacent sur place
	# =====================================================================
	print()
	titre("LES MISES SONT FERMÉES", JAUNE)
	machine_a_ecrire("   La maison analyse les mises...", GRIS)
	print("\n" * 5, end="")
	for secondes in range(config.WAITING_TIME, 0, -1):
		couleur = ROUGE if secondes <= 2 else JAUNE
		dessin = GROS_CHIFFRES.get(str(secondes), [f"   {secondes}   "] * 5)
		ecrire(REMONTER * 5)
		for ligne_chiffre in dessin:
			print(f"{EFFACER_LIGNE}                       {couleur}{GRAS}{ligne_chiffre}{RESET}")
		time.sleep(1)
	ecrire(REMONTER * 5)
	for i in range(5):
		print(EFFACER_LIGNE)
	ecrire(REMONTER * 5)
	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (fin)
	# =====================================================================


def animation(joueurs, sens_gagnant, arret, personne):
	m = config.START_MULTIPLICATOR

	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (début)
	#  Phase 1 : effet "machine à sous" qui hésite entre HAUSSE et BAISSE,
	#  ralentit, puis s'arrête sur le vrai sens choisi par la maison.
	#  (le random ici ne sert qu'à l'effet visuel, il ne change rien au jeu)
	# =====================================================================
	print()
	machine_a_ecrire("   Le marché hésite...", BLANC + GRAS, 0.05)
	attente = 0.05
	symbole = random.choice([config.UP, config.DOWN])
	while attente < 0.45:
		if symbole == config.UP:
			affiche = f"{VERT}{GRAS}  ▲▲▲  HAUSSE  ▲▲▲  {RESET}"
		else:
			affiche = f"{ROUGE}{GRAS}  ▼▼▼  BAISSE  ▼▼▼  {RESET}"
		ecrire(f"\r                 {affiche}{EFFACER_LIGNE}")
		time.sleep(attente)
		attente = attente * 1.18
		symbole = config.DOWN if symbole == config.UP else config.UP
	time.sleep(0.4)
	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (fin)
	# =====================================================================

	if sens_gagnant == config.UP:
		print(f"\r                 {VERT}{GRAS}  ▲▲▲  HAUSSE  ▲▲▲  📈{RESET}{EFFACER_LIGNE}")
	else:
		print(f"\r                 {ROUGE}{GRAS}  ▼▼▼  BAISSE  ▼▼▼  📉{RESET}{EFFACER_LIGNE}")
	time.sleep(0.6)

	if personne.sens != sens_gagnant:
		print(f"\n   {ROUGE}{GRAS}✗ Mauvais sens... tu as perdu dès la phase 1 !{RESET}")
		print(f"   {GRIS}Regarde quand même jusqu'où ça monte...{RESET}\n")
	else:
		print(f"\n   {VERT}{GRAS}✓ Bon sens ! Phase 2 : encaisse avant le crash...{RESET}")
		print(f"   {GRIS}Ton objectif : {JAUNE}x{personne.objectif:.2f}{RESET}\n")
	time.sleep(0.8)

	pas = 0.01   # AIDE DE CLAUDE : montée progressive (pas qui grandit)
	# --- AMÉLIORATION DESIGN — FROM CLAUDE : variables du graphique en direct ---
	points = []
	cash_index = None
	statut = ""
	ecrire("\n" * LIGNES_CADRE)
	# --- fin ---
	while m < arret:
		m = min(m + pas, arret)
		pas = pas * 1.025   # AIDE DE CLAUDE

		# =================================================================
		#  AMÉLIORATION DESIGN — FROM CLAUDE (début)
		#  Graphique en direct : la courbe se dessine dans le terminal,
		#  l'échelle "zoome" quand ça monte, le cœur bat, message de tension
		# =================================================================
		points.append(m)
		if personne.sens == sens_gagnant and not personne.a_encaisse:
			message = f"{JAUNE}🎯 objectif x{personne.objectif:.2f} — encore +{personne.objectif - m:.2f}{RESET}"
		elif personne.a_encaisse:
			message = f"{VERT}💰 tu es à l'abri... les autres tremblent{RESET}"
		elif m < 2.5:
			message = f"{GRIS}ça monte...{RESET}"
		elif m < 5:
			message = f"{JAUNE}ça chauffe 🔥{RESET}"
		else:
			message = f"{ROUGE}{GRAS}ÇA S'ENVOLE 🚀{RESET}"
		dessiner_cadre(points, message, statut, cash_index)
		# =================================================================
		#  AMÉLIORATION DESIGN — FROM CLAUDE (fin)
		# =================================================================
		time.sleep(0.1)

		if (
			personne in joueurs
			and personne.sens == sens_gagnant
			and not personne.a_encaisse
			and personne.objectif <= m
			and personne.objectif < arret
		):
			personne.a_encaisse = True
			# --- AMÉLIORATION DESIGN — FROM CLAUDE : cash-out affiché dans le cadre + bip ---
			cash_index = len(points) - 1
			statut = f"{VERT}{GRAS}💰 CASH OUT à x{personne.objectif:.2f}  →  +{personne.mise * personne.objectif:.2f} €{RESET}"
			ecrire("\a")
			# --- fin ---

	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (début)
	#  Le crash : la courbe vire au rouge, bip, l'écran clignote, gros CRASH
	# =====================================================================
	if not points:
		points.append(arret)
	dessiner_cadre(points, f"{ROUGE}{GRAS}💥 RETOURNEMENT DU MARCHÉ 💥{RESET}", statut, cash_index, crash=True)
	ecrire("\a")
	time.sleep(0.5)
	for i in range(3):
		ecrire(f"\r{FOND_ROUGE}{BLANC}{GRAS}{'  💥 CRASH 💥  '.center(60)}{RESET}")
		time.sleep(0.15)
		ecrire(f"\r{' ' * 64}")
		time.sleep(0.1)
	print("\r", end="")
	explosion()   # AMÉLIORATION DESIGN — FROM CLAUDE : onde de choc
	for ligne_crash in CRASH.split("\n"):
		print(ROUGE + GRAS + "        " + ligne_crash + RESET)
		time.sleep(0.04)
	print(f"   {ROUGE}{GRAS}Le marché s'est retourné à x{arret:.2f}{RESET}")
	time.sleep(1)
	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (fin)
	# =====================================================================


# =========================================================================
#  AMÉLIORATION DESIGN — FROM CLAUDE (début)
#  Dessin du graphique en direct (aucune logique de jeu ici)
# =========================================================================
HAUTEUR_GRAPHE = 10
LARGEUR_GRAPHE = 46
LIGNES_CADRE = HAUTEUR_GRAPHE + 4


def dessiner_cadre(points, message, statut, cash_index=None, crash=False):
	m = points[-1]
	debut = max(0, len(points) - LARGEUR_GRAPHE)
	visibles = points[debut:]
	ymin = 1.90
	ymax = max(m * 1.15, 2.6)
	if crash:
		couleur = ROUGE
	elif m < 2.5:
		couleur = VERT
	elif m < 5:
		couleur = JAUNE
	else:
		couleur = ROUGE
	hauteurs = []
	for v in visibles:
		h = int((v - ymin) / (ymax - ymin) * (HAUTEUR_GRAPHE - 1))
		hauteurs.append(max(0, min(HAUTEUR_GRAPHE - 1, h)))

	coeur = "♥" if len(points) % 2 == 0 else "♡"
	lignes = [f"   {ROUGE}{coeur}{RESET}  {couleur}{GRAS}x{m:6.2f}{RESET}    {message}"]
	for r in range(HAUTEUR_GRAPHE - 1, -1, -1):
		if r in (0, HAUTEUR_GRAPHE // 2, HAUTEUR_GRAPHE - 1):
			etiquette = f"x{ymin + (ymax - ymin) * r / (HAUTEUR_GRAPHE - 1):5.2f}"
		else:
			etiquette = "      "
		rangee = ""
		for i, h in enumerate(hauteurs):
			index = debut + i
			dernier = (i == len(hauteurs) - 1)
			if h == r and crash and dernier:
				rangee += ROUGE + GRAS + "✖" + RESET
			elif h == r and cash_index is not None and index == cash_index:
				rangee += JAUNE + GRAS + "$" + RESET
			elif h == r:
				rangee += couleur + GRAS + "█" + RESET
			elif h > r:
				rangee += couleur + "░" + RESET
			else:
				rangee += " "
		lignes.append(f"   {GRIS}{etiquette} ┤{RESET}{rangee}")
	lignes.append(f"   {GRIS}       └{'─' * LARGEUR_GRAPHE}{RESET}")
	lignes.append(f"   {statut}")
	lignes.append("")

	ecrire(REMONTER * LIGNES_CADRE)
	for texte in lignes:
		print("\r" + texte + EFFACER_LIGNE)
# =========================================================================
#  AMÉLIORATION DESIGN — FROM CLAUDE (fin)
# =========================================================================


def resultats(joueurs, sens_gagnant, arret):
	total = 0
	paye = 0

	for joueur in joueurs:
		total += joueur.mise
		joueur.gain = 0
		if joueur.sens == sens_gagnant and joueur.objectif < arret:
			joueur.gain = joueur.mise * joueur.objectif
			paye += joueur.gain

	gain_maison = total - paye
	pourcentage_maison = (gain_maison / total * 100) if total else 0

	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (début)
	#  Bilan : chaque montant défile comme un compteur avant de s'arrêter
	# =====================================================================
	def compteur(libelle, valeur, couleur, unite="€"):
		for etape in range(1, 21):
			v = valeur * etape / 20
			texte = f"{v:>14,.2f}".replace(",", " ")
			ecrire(f"\r   {libelle} {couleur}{GRAS}{texte} {unite}{RESET}{EFFACER_LIGNE}")
			time.sleep(0.03)
		print()

	print()
	titre("BILAN DE LA MANCHE")
	compteur("Total misé ...........", total, BLANC)
	compteur("Total payé ...........", paye, VERT)
	compteur("Gain de la maison ....", gain_maison, JAUNE)
	compteur("Part de la maison ....", pourcentage_maison, CYAN, "%")
	ligne("─", GRIS)
	# =====================================================================
	#  AMÉLIORATION DESIGN — FROM CLAUDE (fin)
	# =====================================================================
