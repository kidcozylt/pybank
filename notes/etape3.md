Pour le PIN
Variables : essais (compteur) et code_ok (drapeau)
La boucle s'arrête si le code est bon ou si on a fait 3 essais.
Condition : while essais < 3 and not code_ok

Pour le menu
while : on ne sait pas combien de tours l'utilisateur fera.
Le menu est après le PIN, dans if code_ok:, donc jamais affiché si la carte est bloquée.
Montant : on redemande tant que isdigit() est faux, donc pas de plantage sur abc.
isdigit() refuse les négatifs et les virgules : pas gênant, on veut des entiers positifs.