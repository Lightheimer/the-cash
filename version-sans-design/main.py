from manche import jouer_manche


def menu():
	while True:
		print("\n💸💸💸💸💸💸 Jeu de marche 💸💸💸💸💸💸") 
		print("1. Jouer🎮")
		print("2. Règles")
		print("3. Quitter")
		choix = input("Votre choix : ")

		if choix == "1":
			jouer_manche()
		elif choix == "2":
			print("Miser, choisir Hausse (1) ou Baisse (0), fixer un objectif, encaisser avant le crash.")
		elif choix == "3":
			print("Au revoir")
			break
		else:
			print("Choix invalide")


if __name__ == "__main__":
	menu()
