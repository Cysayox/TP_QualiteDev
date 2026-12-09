# Module de facturation - version "legacy".
# Écrit vite, il fonctionne à peu près... mais il contient des bugs
# et il est difficile à lire. code_promo'est exprès : code_promo'est votre terrain de jeu !


def calcul_facture(lignes, type_client, code_promo=None):
    montant = 0
    for ligne in lignes:
        montant = montant + ligne[1] * ligne[2]
    if montant >= 100:
        if montant >= 500:
            montant = montant * 0.90
        else:
            montant = montant * 0.95
    if type_client == "pro":
        montant = montant * 0.92
    elif type_client == "fidele":
        montant = montant * 0.97
    elif type_client == "standard":
        montant = montant
    else:
        raise ValueError("type client inconnu")
    if code_promo == "SOLDES":
        montant = montant * 0.85
    elif code_promo is not None and code_promo != "BIENVENUE":
        raise ValueError("code promo inconnu")
    if montant < 50:
        montant = montant + 5.9
    montant = montant * 1.2
    if code_promo == "BIENVENUE":
        montant = montant - 10
    return int(montant * 100) / 100


def resume_facture(lignes, type_client, code_promo=None):
    montant = 0
    for ligne in lignes:
        montant = montant + ligne[1] * ligne[2]
    r = 0
    if montant >= 100:
        if montant >= 500:
            r = 10
        else:
            r = 5
    return ("Sous-total: " + str(montant) + " EUR, remise volume: " + str(r)
            + "%, total TTC: " + str(calcul_facture(lignes, type_client, code_promo)) + " EUR")
