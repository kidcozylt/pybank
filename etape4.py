# Étape 4 — Rendu des billets
coupures = [50, 20, 10]     # du plus grand au plus petit : l'ordre est essentiel
stock = [2, 5, 20]          # stock[i] = nombre de billets de coupures[i] dans le DAB

montant = int(input("Montant à retirer : "))

# =====================================================
# Partie A : stock illimité
# =====================================================
print()
print("--- Partie A : stock illimité ---")
reste = montant
total_distribue = 0

for billet in coupures:
    nombre = reste // billet      # combien de billets de cette valeur rentrent
    reste = reste % billet        # ce qu'il reste à distribuer
    total_distribue = total_distribue + nombre * billet
    if nombre > 0:
        print(f"{nombre} x {billet} €")

# Vérification : on recalcule le total distribué et on le compare à montant
if total_distribue == montant:
    print(f"OK : {total_distribue} € distribués")
else:
    print(f"Impossible : {total_distribue} € distribués sur {montant} €")

# =====================================================
# Partie B : avec stock limité
# =====================================================
print()
print(f"--- Partie B : avec stock {stock} ---")
reste = montant
nombres = []                      # nombres[i] = billets de coupures[i] à donner

# range(len(...)) car on a besoin de l'indice i pour lire coupures[i] ET stock[i]
for i in range(len(coupures)):
    nombre = reste // coupures[i]
    if nombre > stock[i]:         # "minimum" écrit sans min()
        nombre = stock[i]
    reste = reste - nombre * coupures[i]
    nombres.append(nombre)

# Vérification : on recalcule le total distribué
total_distribue = 0
for i in range(len(coupures)):
    total_distribue = total_distribue + nombres[i] * coupures[i]

if reste == 0 and total_distribue == montant:
    # Retrait possible : seulement maintenant on met à jour le stock
    for i in range(len(coupures)):
        stock[i] = stock[i] - nombres[i]
        if nombres[i] > 0:
            print(f"{nombres[i]} x {coupures[i]} €")
    print(f"Stock restant : {stock}")
else:
    # Retrait impossible : le stock n'est PAS modifié
    print(f"Retrait impossible : il manque {reste} €")
    print(f"Stock inchangé : {stock}")