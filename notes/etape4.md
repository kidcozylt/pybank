A : glouton
180 € : 3 x 50 (reste 30), 1 x 20 (reste 10), 1 x 10 = 5 billets.

180 // 50 = 3 : nombre de billets. 180 % 50 = 30 : ce qu'il reste à distribuer.

Du plus grand au plus petit : sinon 180 // 10 = 18 billets au lieu de 5.

Pseudo-code : pour chaque valeur, nombre = reste // valeur, reste = reste % valeur. Si reste != 0 à la fin : erreur.

Trace 270 € : 50 -> 5 (reste 20) ; 20 -> 1 (reste 0) ; 10 -> 0 (reste 0).

60 € avec 50/30/20 : le glouton prend 50, reste 10 et échoue, alors que 2 x 30 marche. Le glouton ne revient jamais en arrière : il ne trouve pas toujours la solution.


B : stock
coupures[i] et stock[i] ont le même indice : il faut range(len(coupures)).

Pas assez de billets : if nombre > stock[i]: nombre = stock[i] (minimum sans min()).

Impossible si reste != 0 à la fin. On ne touche alors pas au stock : on le met à jour seulement après validation.