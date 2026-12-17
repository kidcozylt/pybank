# Étape 3 — Code PIN et menu
CODE_PIN = "2252"
MAX_ESSAIS = 3
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000
solde = 350

# ---------- Partie A : code PIN ----------
essais = 0          # compteur
code_ok = False     # drapeau

while essais < MAX_ESSAIS and not code_ok:
    saisie = input("Code PIN : ")
    essais = essais + 1
    if saisie == CODE_PIN:     # comparaison str / str
        code_ok = True
    else:
        restants = MAX_ESSAIS - essais
        if restants > 0:
            print(f"Code faux, {restants} essai(s) restant(s)")

if code_ok:
    print("Bienvenue")
else:
    print("Carte bloquée")

# ---------- Partie B : menu (seulement si le PIN est bon) ----------
if code_ok:
    choix = ""
    while choix != "0":
        print()
        print("1. Solde  2. Dépôt  3. Retrait  0. Quitter")
        choix = input("Choix : ")

        if choix == "1":
            print(f"Solde : {solde:.2f} €")

        elif choix == "2" or choix == "3":
            # Redemander tant que la saisie n'est pas un nombre entier positif
            saisie = input("Montant : ")
            while not saisie.isdigit():
                print("Erreur : saisis un nombre entier positif")
                saisie = input("Montant : ")
            montant = int(saisie)

            if choix == "2":
                if montant <= 0:
                    print("Erreur : montant invalide")
                elif montant > PLAFOND_DEPOT:
                    print("Erreur : plafond de dépôt dépassé")
                else:
                    solde = solde + montant
                    print("Dépôt effectué")
            else:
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

        elif choix == "0":
            pass   # la condition du while s'occupe de sortir
        else:
            print("Choix invalide")

    print("Au revoir")