PyBank
Nom : Tessi 
Prénom : Laurenda 
Classe : BTS SIO 2 option SLAM

Simulation d'un distributeur de billets (DAB) en Python, avec un code PIN, un menu, un historique des opérations et quelques statistiques.

Lancer le programme
Avec Python 3, depuis le dossier du projet :

python pybank.py


Code PIN de démonstration : 2252 (3 essais). Solde de départ : 350 €.

Fonctionnalités
Code PIN avec 3 essais, puis « Carte bloquée »
Consultation du solde
Dépôt : montant strictement positif, 2 000 € maximum par opération
Retrait : montant strictement positif, multiple de 10, inférieur ou égal au solde, 500 € maximum par retrait
Rendu des billets (50 €, 20 € et 10 €) avec l'algorithme glouton et un stock limité ; si le retrait est impossible, le stock et le solde ne changent pas
Saisie des montants protégée : le programme redemande tant que la saisie n'est pas un nombre entier
Historique des opérations (dépôts en positif, retraits en négatif)
Statistiques : total, plus gros dépôt, plus gros retrait, nombre de retraits, montant moyen retiré, 3 dernières opérations

Menu
| Choix | Action |
|---:|---|
| 1 | Solde |
| 2 | Dépôt |
| 3 | Retrait |
| 4 | Historique |
| 5 | Statistiques |
| 0 | Quitter |

Fichiers
etape1.py à etape7.py : les versions successives du TP.
/notes/...md: les réponses aux questions « Réfléchis d'abord ».
