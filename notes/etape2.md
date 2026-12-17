SI montant <= 0 
 ALORS erreur "montant invalide" 
SINON SI montant % 10 != 0 
 ALORS erreur "pas un multiple de 10" 
SINON SI montant > solde 
 ALORS erreur "solde insuffisant"    
SINON SI montant > 500 
 ALORS erreur "plafond dépassé" 
SINON solde = solde - montant