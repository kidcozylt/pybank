# Étape 2 — Dépôt et retrait
solde = 350
PLAFOND_RETRAIT = 500   # majuscules : convention pour une constante
PLAFOND_DEPOT = 2000

operation = input("Dépôt (D) ou retrait (R) ? ").upper()
montant = int(input("Montant : "))

if operation == "D":
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant > PLAFOND_DEPOT:
        print("Erreur : plafond de dépôt dépassé")
    else:
        solde = solde + montant
        print("Dépôt effectué")
elif operation == "R":
    if montant <= 0:
        print("Erreur : montant invalide")
    elif montant % 10 != 0:
        print("Erreur : pas un multiple de 10")
    elif montant > solde:
        print("Erreur : solde insuffisant")
    elif montant > PLAFOND_RETRAIT:
        print("Erreur : plafond de retrait dépassé")
    else:
        solde = solde - montant
        print("Retrait effectué")
else:
    print("Opération inconnue")

print(f"Solde : {solde:.2f} €")