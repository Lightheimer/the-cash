import time
import config 

def compte_a_rebours():
	for secondes in range(config.WAITING_TIME, 0, -1):
		print(f"On commence dans ...{secondes}...")
		time.sleep(1)

def animation(joueurs, sens_gagnant, arret, personne):
	m = config.START_MULTIPLICATOR
	# =====================================================================
	#  AIDE DE CLAUDE (début) : révélation du sens avec suspense
	# =====================================================================
	print("Le marché part en", end="", flush=True)
	for i in range(3):
		print(".", end="", flush=True)
		time.sleep(0.7)
	if sens_gagnant == config.UP:
		print(" HAUSSE 📈")
	else:
		print(" BAISSE 📉")

	if personne.sens != sens_gagnant:
		print("Mauvais sens... tu as perdu dès la phase 1 !")
	else:
		print("Bon sens ! Phase 2 : encaisse avant le crash...")
	# =====================================================================
	#  AIDE DE CLAUDE (fin)
	# =====================================================================

	pas = 0.01   # AIDE DE CLAUDE : montée progressive (pas qui grandit)
	while m < arret:
		m = min(m + pas, arret)
		pas = pas * 1.025   # AIDE DE CLAUDE
		print(f"   x{m:.2f}   ", end="\r")
		time.sleep(0.1)

		if (
			personne in joueurs
			and personne.sens == sens_gagnant
			and not personne.a_encaisse
			and personne.objectif <= m
			and personne.objectif < arret
		):
			personne.a_encaisse = True
			print(f"\nCASH OUT à x{personne.objectif:.2f}")

	print(f"\n ❌❌💀💀💀❌❌ CRASH à x{arret:.2f}")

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
	print(f"Total misé💸💸💸 : {total:.2f} € 💸💸💸")
	print(f"Total payé 💸💸💸 : {paye:.2f} € 💸💸💸")
	print(f"Gain de la maison💸💸💸 : {gain_maison:.2f} € 💸💸💸")
	print(f"Pourcentage de la maison 💸💸💸 : {pourcentage_maison:.2f}% 💸💸💸")
