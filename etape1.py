# Étape 1 — Fiche client

# 1. Variables du client
nom = "Dupont"            # str : du texte
prenom = "Camille"        # str : du texte
# float : le solde a des centimes. Attention : 0.1 + 0.2 donne 0.30000000000000004,
# donc on affiche toujours avec 2 décimales (alternative plus rigoureuse : int en centimes).
solde = 350.0
# str : le zéro initial compte ("0420" != 420) et on ne fait jamais de calcul sur un PIN.
code_pin = "0420"
est_bloque = False        # bool : seulement deux états possibles

# 2. Affichage de la fiche
print(f"Client : {prenom} {nom}")
print(f"Solde : {solde:.2f} €")
print(f"Carte bloquée : {est_bloque}")

print("--- Types des variables ---")
print(f"nom        : {type(nom)}")
print(f"prenom     : {type(prenom)}")
print(f"solde      : {type(solde)}")
print(f"code_pin   : {type(code_pin)}")
print(f"est_bloque : {type(est_bloque)}")

# 3. Ajout d'un montant
# input() renvoie TOUJOURS un str : il faut convertir avant d'additionner.
# float() accepte "50" et "12.5" ; int() planterait sur "12.5".
montant = float(input("Montant à ajouter : "))
solde = solde + montant   # sans cette réaffectation, le solde ne change pas
print(f"Nouveau solde : {solde:.2f} €")