# Étape 5 — Historique et statistiques
print("--- Partie 1 : exercice sur une liste fixe ---")
historique = [200, -50, -100, 300, -20]

if len(historique) == 0:
    print("Aucune opération")   # évite historique[0] (IndexError) et la division par zéro
else:
    # 1. Affichage numéroté
    for i in range(len(historique)):
        print(f"{i + 1}. {historique[i]:+} €")   # :+ affiche toujours le signe

    # 2. Somme (accumulateur initialisé à 0)
    total = 0
    for op in historique:
        total = total + op
    print(f"Variation totale : {total:+} €")

    # 3. Plus gros dépôt et plus gros retrait (sans max ni min)
    plus_gros_depot = None
    plus_gros_retrait = None
    for op in historique:
        if op > 0:
            if plus_gros_depot is None or op > plus_gros_depot:
                plus_gros_depot = op
        elif op < 0:
            retrait = -op    # on compare des montants positifs
            if plus_gros_retrait is None or retrait > plus_gros_retrait:
                plus_gros_retrait = retrait

    if plus_gros_depot is None:
        print("Plus gros dépôt : aucun")
    else:
        print(f"Plus gros dépôt : {plus_gros_depot} €")
    if plus_gros_retrait is None:
        print("Plus gros retrait : aucun")
    else:
        print(f"Plus gros retrait : {plus_gros_retrait} €")

    # 4. Nombre de retraits et montant moyen retiré
    nb_retraits = 0
    somme_retraits = 0
    for op in historique:
        if op < 0:
            nb_retraits = nb_retraits + 1
            somme_retraits = somme_retraits - op
    print(f"Nombre de retraits : {nb_retraits}")
    if nb_retraits > 0:
        moyenne = somme_retraits / nb_retraits
        print(f"Montant moyen retiré : {moyenne:.2f} €")
    else:
        print("Montant moyen retiré : aucun retrait")

    # 5. Les 3 dernières opérations (tranche avec index négatif)
    print("3 dernières opérations :")
    for op in historique[-3:]:
        print(f"  {op:+} €")


# =====================================================
# Partie 2 : menu complet
# =====================================================
print()
print("--- Partie 2 : menu complet ---")
CODE_PIN = "1234"
MAX_ESSAIS = 3
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

solde = 350
coupures = [50, 20, 10]
stock = [2, 5, 20]
historique = []     # on repart d'un historique vide (dépôt en positif, retrait en négatif)

# ---------- Code PIN ----------
essais = 0
code_ok = False
while essais < MAX_ESSAIS and not code_ok:
    saisie = input("Code PIN : ")
    essais = essais + 1
    if saisie == CODE_PIN:
        code_ok = True
    else:
        restants = MAX_ESSAIS - essais
        if restants > 0:
            print(f"Code faux, {restants} essai(s) restant(s)")

if code_ok:
    print("Bienvenue")
else:
    print("Carte bloquée")

# ---------- Menu ----------
if code_ok:
    choix = ""
    while choix != "0":
        print()
        print("1. Solde  2. Dépôt  3. Retrait  4. Historique  5. Statistiques  0. Quitter")
        choix = input("Choix : ")

        if choix == "1":
            print(f"Solde : {solde:.2f} €")

        elif choix == "2" or choix == "3":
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
                    historique.append(montant)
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
                    # Rendu des billets avec stock (étape 4)
                    reste = montant
                    nombres = []
                    for i in range(len(coupures)):
                        nombre = reste // coupures[i]
                        if nombre > stock[i]:
                            nombre = stock[i]
                        reste = reste - nombre * coupures[i]
                        nombres.append(nombre)

                    if reste != 0:
                        print("Erreur : le DAB ne peut pas rendre ce montant (billets indisponibles)")
                    else:
                        for i in range(len(coupures)):
                            stock[i] = stock[i] - nombres[i]
                            if nombres[i] > 0:
                                print(f"{nombres[i]} x {coupures[i]} €")
                        solde = solde - montant
                        historique.append(-montant)
                        print("Retrait effectué")

        elif choix == "4":
            if len(historique) == 0:
                print("Aucune opération")
            else:
                for i in range(len(historique)):
                    print(f"{i + 1}. {historique[i]:+} €")

        elif choix == "5":
            if len(historique) == 0:
                print("Aucune opération")
            else:
                total = 0
                for op in historique:
                    total = total + op

                plus_gros_depot = None
                plus_gros_retrait = None
                nb_retraits = 0
                somme_retraits = 0
                for op in historique:
                    if op > 0:
                        if plus_gros_depot is None or op > plus_gros_depot:
                            plus_gros_depot = op
                    elif op < 0:
                        retrait = -op
                        nb_retraits = nb_retraits + 1
                        somme_retraits = somme_retraits + retrait
                        if plus_gros_retrait is None or retrait > plus_gros_retrait:
                            plus_gros_retrait = retrait

                print(f"Variation totale : {total:+} €")
                if plus_gros_depot is None:
                    print("Plus gros dépôt : aucun")
                else:
                    print(f"Plus gros dépôt : {plus_gros_depot} €")
                if plus_gros_retrait is None:
                    print("Plus gros retrait : aucun")
                else:
                    print(f"Plus gros retrait : {plus_gros_retrait} €")
                print(f"Nombre de retraits : {nb_retraits}")
                if nb_retraits > 0:
                    print(f"Montant moyen retiré : {somme_retraits / nb_retraits:.2f} €")
                else:
                    print("Montant moyen retiré : aucun retrait")

        elif choix == "0":
            pass
        else:
            print("Choix invalide")

    print("Au revoir")