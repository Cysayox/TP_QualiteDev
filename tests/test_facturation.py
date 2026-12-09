"""Tests du module de facturation.

Les deux premiers tests sont fournis (ils passent). À vous d'écrire les autres,
en TP 1 puis en TD. Rappel : calculez les résultats attendus A LA MAIN d'après
la spécification (README.md), jamais en recopiant ce que renvoie le programme !
"""
import pytest
from facturation import calcul_facture


# --- Exemples fournis --------------------------------------------------------

def test_petite_facture_avec_frais_de_port():
    # 2 EUR x 10 = 20 EUR HT, moins de 50 EUR -> + 5,90 EUR de port
    # (20 + 5,90) x 1,20 = 31,08 EUR TTC
    assert calcul_facture([("stylo", 2.0, 10)], "standard") == pytest.approx(31.08)


def test_port_offert_a_partir_de_50_euros():
    # 5 EUR x 10 = 50 EUR HT -> port offert -> 50 x 1,20 = 60 EUR TTC
    assert calcul_facture([("cahier", 5.0, 10)], "standard") == pytest.approx(60.0)


# --- À compléter (TP 1) ------------------------------------------------------

def test_remise_volume_5_pourcent():
    attendu = 200 * 0.95 * 1.2  # TODO : 200 EUR -> remise -> port ? -> TVA ?
    assert calcul_facture([("a", 200.0, 1)], "standard") == pytest.approx(attendu)


def test_remise_volume_valeur_limite_100():
    attendu = 100 * 0.95 * 1.2   # TODO
    assert calcul_facture([("a", 100.0, 1)], "standard") == pytest.approx(attendu)

def test_facture_vide_refusee():
    # TODO : utilisez pytest.raises comme dans l'exercice 1.1
    with pytest.raises(ValueError):
        calcul_facture([], "")

# --- À compléter (TD) --------------------------------------------------------
# Ajoutez ici vos tests issus de votre tableau de partitions / valeurs limites.
# Astuce : @pytest.mark.parametrize évite de répéter le même test 10 fois
# (voir le notebook 02).
