import config 
class Joueur:

    def __init__(self,nom, mise, sens, objectif):
        self.nom = nom
        self.mise = mise
        self.sens = sens
        self.objectif = objectif 
        self.a_encaisse = False
        self.gain = 0

    def afficher(self):
        if self.sens == config.UP:
            choix_sens = "Hausse"
        else: 
            choix_sens = "Baisse"
        return f"{self.nom} | mise {self.mise} | {choix_sens} | objectif x{self.objectif}"

if __name__ == "__main__":
    j1 = Joueur("Junior", 150, config.UP, 2.5)
    j2= Joueur("Bot_13", 50, config.DOWN,1.98)
    print(j1.afficher())
    print(j2.afficher())