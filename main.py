from manche import jouer_manche
# --- AMÉLIORATION DESIGN — FROM CLAUDE : menu, couleurs, règles et écrans ---
from style import VERT, ROUGE, JAUNE, CYAN, GRIS, GRAS, RESET, effacer_ecran, demarrage, banniere, titre, ligne


def afficher_regles():
	print()
	titre("THE CASH — RÈGLES DU JEU", JAUNE)
	print(f"   {GRAS}1.{RESET} Tu choisis ta mise.")
	print(f"   {GRAS}2.{RESET} Tu paries sur le sens du marché : {VERT}1 = Hausse{RESET} ou {ROUGE}0 = Baisse{RESET}.")
	print(f"   {GRAS}3.{RESET} Tu fixes ton objectif d'encaissement (minimum x1.92).")
	print(f"   {GRAS}4.{RESET} Mauvais sens : tu perds ta mise tout de suite.")
	print(f"   {GRAS}5.{RESET} Bon sens : le multiplicateur monte à partir de x1.92.")
	print(f"   {GRAS}6.{RESET} S'il atteint ton objectif avant le {ROUGE}CRASH{RESET}, tu gagnes mise × objectif.")
	ligne("─", GRIS)


# --- AMÉLIORATION DESIGN — FROM CLAUDE : présentation du menu (la logique if/elif est d'origine) ---
def menu():
	demarrage()
	banniere()
	while True:
		print()
		titre("MENU PRINCIPAL")
		print(f"   {VERT}[1]{RESET} 🎮 Jouer une manche")
		print(f"   {JAUNE}[2]{RESET} 📜 Règles du jeu")
		print(f"   {ROUGE}[3]{RESET} 🚪 Quitter")
		ligne("─", GRIS)
		choix = input(f"   {GRAS}Ton choix : {RESET}")

		if choix == "1":
			effacer_ecran()
			titre("THE CASH — NOUVELLE MANCHE", VERT)
			jouer_manche()
			input(f"\n   {GRIS}Appuie sur Entrée pour revenir au menu...{RESET}")
			effacer_ecran()
			banniere()
		elif choix == "2":
			afficher_regles()
		elif choix == "3":
			print(f"\n   {CYAN}Merci d'avoir joué à THE CASH. À bientôt ! 👋{RESET}\n")
			break
		else:
			print(f"   {ROUGE}Choix invalide, tape 1, 2 ou 3.{RESET}")


if __name__ == "__main__":
	menu()
