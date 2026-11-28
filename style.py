# =====================================================================
#  AMÉLIORATION DESIGN — FROM CLAUDE
#  Tout ce fichier est de l'habillage visuel (couleurs, écrans, effets,
#  cinématique d'ouverture). Il ne contient AUCUNE logique de jeu :
#  les règles et les calculs sont dans maison.py, affichage.py et manche.py.
# =====================================================================
import os
import sys
import time
import math
import random
import shutil

try:
    import msvcrt          # Windows : permet de passer la cinématique avec une touche
except ImportError:
    msvcrt = None

os.system("")  # active les couleurs ANSI dans la console Windows

_rng = random.Random()     # hasard réservé aux effets visuels (n'influence pas le jeu)

VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
CYAN = "\033[96m"
GRIS = "\033[90m"
BLANC = "\033[97m"
GRAS = "\033[1m"
FOND_ROUGE = "\033[41m"
FOND_VERT = "\033[42m"
RESET = "\033[0m"
REMONTER = "\033[F"        # remonte le curseur d'une ligne
EFFACER_LIGNE = "\033[K"   # efface la fin de la ligne
HAUT = "\033[H"            # curseur en haut à gauche
CACHER_CURSEUR = "\033[?25l"
MONTRER_CURSEUR = "\033[?25h"

LARGEUR = 60


# ---------------------------------------------------------------------
#  Centrage automatique : chaque ligne affichée reçoit une marge à gauche
#  calculée d'après la taille de la fenêtre (aucun print du jeu à modifier)
# ---------------------------------------------------------------------
class _Centreur:
    def __init__(self, flux):
        self.flux = flux
        self.debut = True
        self.marge = ""

    def write(self, texte):
        sortie = []
        i = 0
        while i < len(texte):
            c = texte[i]
            if c == "\033" and i + 1 < len(texte) and texte[i + 1] == "[":
                j = i + 2
                while j < len(texte) and not texte[j].isalpha():
                    j += 1
                sequence = texte[i:j + 1]
                sortie.append(sequence)
                if sequence[-1:] in ("F", "H", "J"):
                    self.debut = True
                i = j + 1
                continue
            if c in "\r\n":
                sortie.append(c)
                self.debut = True
            else:
                if self.debut:
                    sortie.append(self.marge)
                    self.debut = False
                sortie.append(c)
            i += 1
        return self.flux.write("".join(sortie))

    def flush(self):
        self.flux.flush()

    def __getattr__(self, nom):
        return getattr(self.flux, nom)


def taille_fenetre():
    t = shutil.get_terminal_size((100, 30))
    return t.columns, t.lines


if sys.stdout.isatty() or os.environ.get("THECASH_CENTRER"):
    sys.stdout = _Centreur(sys.stdout)


def centrer(largeur_contenu):
    if isinstance(sys.stdout, _Centreur):
        colonnes = taille_fenetre()[0]
        sys.stdout.marge = " " * max(0, (colonnes - largeur_contenu) // 2)


def marge_haute():
    lignes = taille_fenetre()[1]
    return max(0, (lignes - 32) // 3)
ECRAN = 68                 # largeur utilisée par la cinématique
DEGRADE_OR = [230, 229, 228, 221, 220, 214]


def effacer_ecran():
    sys.stdout.write("\033[2J\033[3J\033[H" + "\n" * marge_haute())
    sys.stdout.flush()


def ecrire(texte):
    sys.stdout.write(texte)
    sys.stdout.flush()


def ligne(caractere="═", couleur=CYAN):
    print(couleur + caractere * LARGEUR + RESET)


def titre(texte, couleur=CYAN):
    ligne("═", couleur)
    print(couleur + GRAS + texte.center(LARGEUR) + RESET)
    ligne("═", couleur)


def machine_a_ecrire(texte, couleur="", vitesse=0.03):
    # Affiche le texte lettre par lettre
    for lettre in texte:
        ecrire(couleur + lettre + RESET)
        time.sleep(vitesse)
    print()


# ---------------------------------------------------------------------
#  Grandes lettres en blocs
# ---------------------------------------------------------------------
LETTRES = {
    "T": ["████████╗", "╚══██╔══╝", "   ██║", "   ██║", "   ██║", "   ╚═╝"],
    "H": ["██╗  ██╗", "██║  ██║", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
    "E": ["███████╗", "██╔════╝", "█████╗", "██╔══╝", "███████╗", "╚══════╝"],
    "C": [" ██████╗", "██╔════╝", "██║", "██║", "╚██████╗", " ╚═════╝"],
    "A": [" █████╗", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
    "S": ["███████╗", "██╔════╝", "███████╗", "╚════██║", "███████║", "╚══════╝"],
    "G": [" ██████╗", "██╔════╝", "██║  ███╗", "██║   ██║", "╚██████╔╝", " ╚═════╝"],
    "N": ["███╗   ██╗", "████╗  ██║", "██╔██╗ ██║", "██║╚██╗██║", "██║ ╚████║", "╚═╝  ╚═══╝"],
    "P": ["██████╗", "██╔══██╗", "██████╔╝", "██╔═══╝", "██║", "╚═╝"],
    "R": ["██████╗", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
    "D": ["██████╗", "██╔══██╗", "██║  ██║", "██║  ██║", "██████╔╝", "╚═════╝"],
    "U": ["██╗   ██╗", "██║   ██║", "██║   ██║", "██║   ██║", "╚██████╔╝", " ╚═════╝"],
    "!": ["██╗", "██║", "██║", "╚═╝", "██╗", "╚═╝"],
    " ": ["   "] * 6,
}
for _lettre, _dessin in LETTRES.items():
    _largeur = max(len(l) for l in _dessin)
    LETTRES[_lettre] = [l.ljust(_largeur) for l in _dessin]


def grand_texte(mot):
    lignes = [""] * 6
    for lettre in mot:
        for i in range(6):
            lignes[i] += LETTRES[lettre][i]
    return lignes


LOGO = "\n".join(grand_texte("THE CASH"))
CRASH = "\n".join(grand_texte("CRASH"))
GAGNE = "\n".join(grand_texte("GAGNE !"))
PERDU = "\n".join(grand_texte("PERDU"))

GROS_CHIFFRES = {
    "1": ["   ██   ", "  ███   ", "   ██   ", "   ██   ", "  ████  "],
    "2": [" █████  ", "     ██ ", "  ████  ", " ██     ", " ██████ "],
    "3": [" █████  ", "     ██ ", "  ████  ", "     ██ ", " █████  "],
    "4": [" ██  ██ ", " ██  ██ ", " ██████ ", "     ██ ", "     ██ "],
    "5": [" ██████ ", " ██     ", " █████  ", "     ██ ", " █████  "],
    "6": ["  ████  ", " ██     ", " █████  ", " ██  ██ ", "  ████  "],
    "7": [" ██████ ", "     ██ ", "    ██  ", "   ██   ", "   ██   "],
    "8": ["  ████  ", " ██  ██ ", "  ████  ", " ██  ██ ", "  ████  "],
    "9": ["  ████  ", " ██  ██ ", "  █████ ", "     ██ ", "  ████  "],
}


def dessiner_logo(colonne_brillante=None):
    # Logo doré en dégradé ; colonne_brillante = reflet blanc qui traverse le logo
    for i, l in enumerate(grand_texte("THE CASH")):
        couleur = f"\033[38;5;{DEGRADE_OR[i]}m"
        if colonne_brillante is None:
            print("\r" + couleur + GRAS + l + RESET + EFFACER_LIGNE)
        else:
            a = max(0, colonne_brillante)
            b = max(0, colonne_brillante + 5)
            print("\r" + couleur + GRAS + l[:a] + BLANC + l[a:b] + couleur + l[b:] + RESET + EFFACER_LIGNE)


def banniere():
    print()
    dessiner_logo()
    print(GRIS + "Mise. Choisis ton camp. Encaisse avant le crash.".center(LARGEUR) + RESET + EFFACER_LIGNE)


def reveler(lignes, couleur, marge="", etapes=12, delai=0.05):
    # Effet "décodage" : des symboles aléatoires se transforment en texte
    glyphes = "█▓▒░╗╔║═$#%"
    ecrire("\n" * len(lignes))
    for etape in range(1, etapes + 1):
        ecrire(REMONTER * len(lignes))
        for l in lignes:
            sortie = ""
            for c in l:
                if c == " ":
                    sortie += " "
                elif _rng.random() < etape / etapes:
                    sortie += c
                else:
                    sortie += _rng.choice(glyphes)
            print("\r" + marge + couleur + GRAS + sortie + RESET + EFFACER_LIGNE)
        time.sleep(delai)


def explosion():
    # Onde de choc sur une ligne, au moment du crash
    for rayon in range(1, 30, 2):
        onde = "░▒▓" + "█" * (rayon * 2) + "▓▒░"
        couleur = JAUNE if rayon < 10 else ROUGE
        ecrire("\r" + couleur + GRAS + onde.center(LARGEUR + 6) + RESET + EFFACER_LIGNE)
        time.sleep(0.025)
    ecrire("\r" + EFFACER_LIGNE)


# ---------------------------------------------------------------------
#  Cinématique d'ouverture (une touche du clavier permet de la passer)
# ---------------------------------------------------------------------
class Passer(Exception):
    pass


def attendre(duree):
    if msvcrt is not None and msvcrt.kbhit():
        msvcrt.getch()
        raise Passer()
    time.sleep(duree)


def _scene_texte():
    centrer(ECRAN)
    effacer_ecran()
    ecrire("\n" * max(4, taille_fenetre()[1] // 3 - marge_haute()))
    phrases = [
        ("27 NOVEMBRE 2026  ·  SALLE DES MARCHÉS", GRIS),
        ("1 000 traders. Une seule courbe.", BLANC + GRAS),
        ("Personne ne sait quand elle va tomber.", ROUGE + GRAS),
    ]
    for texte, couleur in phrases:
        ecrire(" " * ((ECRAN - len(texte)) // 2))
        for lettre in texte:
            ecrire(couleur + lettre + RESET)
            attendre(0.035)
        print("\n")
        attendre(0.55)
    attendre(0.4)


def _scene_pluie():
    # Pluie de cotations vertes et rouges qui envahit l'écran
    colonnes, rangs = taille_fenetre()
    nb_col = max(8, min(18, (colonnes - 6) // 7))
    nb_rangs = max(16, min(30, rangs - 2))
    centrer(nb_col * 7)
    effacer_ecran()
    for image in range(22):
        lignes = []
        for r in range(nb_rangs):
            l = ""
            for t in range(nb_col):
                v = _rng.uniform(0.1, 9.9)
                if _rng.random() > (image + 2) / 20:
                    l += "      "
                elif _rng.random() < 0.5:
                    l += f"{VERT}▲{v:4.2f}{RESET} "
                else:
                    l += f"{ROUGE}▼{v:4.2f}{RESET} "
            lignes.append(l)
        if image >= 12:
            milieu = nb_rangs // 2
            lignes[milieu - 1] = ""
            lignes[milieu] = f"{BLANC}{GRAS}{'◆   LE MARCHÉ OUVRE   ◆'.center(nb_col * 7)}{RESET}"
            lignes[milieu + 1] = ""
        ecrire(HAUT + "\n".join(x + EFFACER_LIGNE for x in lignes) + "\n")
        attendre(0.07)


def _scene_courbe():
    # La courbe s'envole de x1.92 à x75 en accélérant, l'échelle zoome
    colonnes, rangs = taille_fenetre()
    largeur = max(50, min(130, colonnes - 14))
    hauteur = max(12, min(30, rangs - 8))
    centrer(largeur + 4)
    effacer_ecran()
    k = math.log(75 / 1.92) / (largeur - 1)
    valeurs = [1.92 * math.exp(k * i) for i in range(largeur)]
    message = ""
    for n in range(2, largeur + 1):
        m = valeurs[n - 1]
        ymax = max(m * 1.12, 2.6)
        couleur = VERT if m < 3 else (JAUNE if m < 15 else ROUGE)
        if n % 7 == 0 and n < largeur - 12:
            message = f"{GRIS}Bot_{_rng.randint(1, 999)} encaisse à x{m:.2f}{RESET}"
        if n >= largeur - 12:
            message = f"{ROUGE}{GRAS}PLUS PERSONNE N'ENCAISSE...{RESET}"
        coeur = "♥" if n % 2 else "♡"
        lignes = ["", f"{ROUGE}{coeur} EN DIRECT{RESET}    {couleur}{GRAS}x{m:6.2f}{RESET}    {message}", ""]
        for r in range(hauteur - 1, -1, -1):
            rangee = ""
            for i in range(n):
                h = int((valeurs[i] - 1.9) / (ymax - 1.9) * (hauteur - 1))
                rangee += "█" if h == r else ("░" if h > r else " ")
            lignes.append(f"{GRIS}│{RESET}{couleur}{rangee}{RESET}")
        lignes.append(f"{GRIS}└{'─' * largeur}{RESET}")
        ecrire(HAUT + "\n" * marge_haute() + "\n".join(x + EFFACER_LIGNE for x in lignes) + "\n")
        attendre(max(0.012, 0.07 - n * 0.001) * 62 / largeur)
    attendre(0.35)


def _scene_crash():
    # Flash rouge plein écran, puis le mot CRASH qui tremble
    colonnes, rangs = taille_fenetre()
    centrer(colonnes)
    for i in range(3):
        ecrire(HAUT + "\n".join(FOND_ROUGE + " " * colonnes + RESET for r in range(rangs - 1)))
        attendre(0.07)
        effacer_ecran()
        attendre(0.06)
    ecrire("\a")
    lignes = grand_texte("CRASH")
    base = (colonnes - len(lignes[0])) // 2
    for secousse in range(9):
        marge = " " * max(0, base + _rng.randint(-2, 2))
        ecrire(HAUT + "\n" * (rangs // 2 - 4) + "\n".join(marge + ROUGE + GRAS + l + RESET + EFFACER_LIGNE for l in lignes) + "\n")
        attendre(0.06)
    attendre(0.7)


def _scene_logo():
    # Le logo se "décode", puis un reflet blanc le traverse
    centrer(len(grand_texte("THE CASH")[0]))
    effacer_ecran()
    print()
    reveler(grand_texte("THE CASH"), f"\033[38;5;220m", "", 14, 0.05)
    for colonne in range(-5, 62, 3):
        ecrire(REMONTER * 6)
        dessiner_logo(colonne)
        time.sleep(0.02)
    ecrire(REMONTER * 6)
    dessiner_logo()
    slogan = "Mise. Choisis ton camp. Encaisse avant le crash."
    ecrire(" " * ((LARGEUR - len(slogan)) // 2))
    machine_a_ecrire(slogan, GRIS, 0.02)
    time.sleep(0.5)
    centrer(LARGEUR)
    effacer_ecran()


def demarrage():
    ecrire(CACHER_CURSEUR)
    try:
        try:
            _scene_texte()
            _scene_pluie()
            _scene_courbe()
            _scene_crash()
        except Passer:
            pass
        _scene_logo()
    finally:
        centrer(LARGEUR)
        ecrire(MONTRER_CURSEUR)


# ---------------------------------------------------------------------
#  Écrans de fin
# ---------------------------------------------------------------------
def ecran_victoire(nom, gain):
    ecrire("\a" + CACHER_CURSEUR)
    hauteur = 7
    ecrire("\n" * hauteur)
    for image in range(16):                      # pluie de billets
        ecrire(REMONTER * hauteur)
        for r in range(hauteur):
            l = ""
            for c in range(LARGEUR):
                if _rng.random() < 0.12:
                    l += _rng.choice([VERT, JAUNE, CYAN, BLANC]) + _rng.choice("$€✦*") + RESET
                else:
                    l += " "
            print("\r" + l + EFFACER_LIGNE)
        time.sleep(0.06)
    ecrire(REMONTER * hauteur)
    for r in range(hauteur):
        print("\r" + EFFACER_LIGNE)
    ecrire(REMONTER * hauteur)
    reveler(grand_texte("GAGNE !"), VERT, "     ")
    for etape in range(1, 26):                   # le gain défile
        montant = f"{gain * etape / 25:,.2f}".replace(",", " ")
        ecrire(f"\r   {JAUNE}{GRAS}🏆 Bravo {nom}, tu repars avec + {montant} € !{RESET}{EFFACER_LIGNE}")
        time.sleep(0.03)
    print()
    ecrire(MONTRER_CURSEUR)


def ecran_defaite(nom):
    reveler(grand_texte("PERDU"), ROUGE, "         ")
    machine_a_ecrire(f"   😞 Dommage {nom}, le marché a gardé ta mise.", GRIS, 0.03)


def random_confetti():
    couleur = _rng.choice([VERT, JAUNE, CYAN, ROUGE, BLANC])
    return couleur + _rng.choice(["*", "✦", "•", "$", "·", " ", " "]) + RESET
centrer(LARGEUR)
