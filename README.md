# 💰 THE CASH

> Mise. Choisis ton camp. Encaisse avant le crash.

**THE CASH** est un jeu de marché « Hausse / Baisse » codé en **Python**, qui se joue entièrement dans le **terminal**.
Projet Python demandé par **M. Youssef Boughanmi** dans le cadre du cours de conception à **ITIC Paris**, pour évaluation (novembre 2026).

Le dépôt contient **deux versions** du jeu :

- **Version avec design** (à la racine du dépôt) : la version finale, avec la cinématique et les animations réalisées avec Claude, comme demandé dans la consigne.
- **Version sans design** (dossier [`version-sans-design/`](version-sans-design/)) : la même logique de jeu, avec un affichage simple.

## 🎯 Inspiration

Le jeu s'inspire du « jeu du marché » du site **Oddelyx** : on parie sur le sens d'une courbe, puis un multiplicateur
démarre à **x1.92** et grimpe jusqu'à un crash imprévisible. Il faut encaisser avant.
Ici, tout est recréé de zéro, avec de l'**argent fictif** : aucun vrai pari.

## 🕹️ Règles

1. Le joueur choisit sa **mise**.
2. Il parie sur le **sens** du marché : `1` = Hausse, `0` = Baisse.
3. Il fixe son **objectif d'encaissement** (minimum x1.92).
4. **Mauvais sens** : la mise est perdue tout de suite.
5. **Bon sens** : le multiplicateur monte à partir de x1.92.
6. S'il atteint l'objectif **avant le crash**, le joueur gagne `mise × objectif`.

Chaque manche oppose le joueur à **999 bots** qui misent au hasard.

## 🏦 Le cerveau de la maison

Pendant le compte à rebours, la maison calcule le résultat pour garder **au moins 75 %** des mises :

1. elle additionne toutes les mises : le budget redistribuable vaut **25 %** du total ;
2. elle fait gagner le sens sur lequel il y a **le moins d'argent** ;
3. elle trie les gagnants par objectif, du plus prudent au plus risqué ;
4. elle les paie un par un : le premier qui ferait dépasser le budget fixe le multiplicateur maximum ;
5. elle tire le crash au hasard entre x1.92 et ce maximum.

Testé sur 2 000 manches simulées : la maison garde toujours au moins 75 % (88 % en moyenne).

> ⚠️ Un jeu qui choisit son résultat selon les mises est un jeu truqué. C'est un exercice de programmation :
> avec de l'argent réel, ce serait illégal.

## ▶️ Lancer le jeu

Prérequis : **Python 3.10 ou plus**, aucune bibliothèque à installer.

```bash
# Version avec design
python main.py

# Version sans design
cd version-sans-design
python main.py
```

Sous Windows, double-cliquez sur **`Lancer_le_jeu.bat`** : le jeu s'ouvre en plein écran dans Windows Terminal.
Pour un meilleur rendu, utilisez un terminal moderne (Windows Terminal, terminal de VS Code) et agrandissez la police avec `Ctrl` + `+`.

## 🗂️ Structure du projet

| Fichier | Rôle |
|---|---|
| `main.py` | Menu principal et lancement du jeu |
| `manche.py` | Enchaîne les étapes d'une manche |
| `maison.py` | Algorithme de la maison : sens gagnant, budget, point de crash |
| `affichage.py` | Compte à rebours, animation du multiplicateur, bilan |
| `creation.py` | Création du joueur (saisies) et des 999 bots |
| `joueur.py` | Classe `Joueur` |
| `config.py` | Constantes du jeu (x1.92, 75 %, durée du gel, nombre de bots) |
| `style.py` | Couleurs, cinématique d'ouverture et effets visuels |
| `version-sans-design/` | La même logique de jeu, sans le design |
| `THE_CASH.pptx` | Présentation du projet |
| `captures/` | Captures d'écran du jeu |

## 🐍 Notions Python utilisées

Classes (`__init__`, `self`), module `random`, conditions `if / elif / else`, boucles, listes en compréhension,
tri avec `sorted(..., key=lambda ...)`, gestion d'erreurs `try / except`, f-strings, `time.sleep` et codes couleur ANSI.

## 🤝 Transparence

- **Codé par Junior Samuel Koudji** : l'analyse du jeu, l'algorithme de la maison et la logique du jeu
  (`config`, `joueur`, `maison`, `manche`, `main`, création des bots, calcul des résultats),
  avec une IA utilisée comme tuteur (explications, squelettes, corrections).
- **Amélioré avec l'IA (Claude), comme demandé dans la consigne** : le design (`style.py`, animations d'`affichage.py`, écrans du menu)
  et la gestion des erreurs de saisie. Chaque partie concernée est balisée dans le code par un commentaire
  `FROM CLAUDE` ou `AIDE DE CLAUDE`. La logique du jeu n'a pas été modifiée.

---

*Junior Samuel Koudji — ITIC Paris — 2026*
