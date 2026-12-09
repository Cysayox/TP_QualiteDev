# R5.A.08 Qualité de développement - Séance 1

**Tester pour pouvoir changer le code sans peur** (BUT Informatique 3ᵉ année, parcours A)

## Démarrer

**Le plus simple : GitHub Codespaces** (bouton vert *Code* > *Codespaces* > *Create*). Tout s'installe automatiquement.

**En local :**
```bash
python -m venv .venv && source .venv/bin/activate    # Windows : .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

## Parcours de la séance

| Ordre | Fichier | Format | Durée indicative |
|---|---|---|---|
| 1 | `notebooks/01_tp_premiers_tests.ipynb` | TP | 50 min |
| 2 | `notebooks/02_td_jeux_de_tests.ipynb` | TD en binôme | 50 min |
| 3 | `notebooks/03_tp_refactoring.ipynb` | TP | 45 min |

Le cours (support) est distribué séparément. Les commandes utiles : `pytest`, `pytest -v`, `pytest -x`, `pytest -k nom`, `pytest --cov=src --cov-branch --cov-report=term-missing`.

## Organisation du dépôt

```
src/facturation.py          # le module à tester puis nettoyer (volontairement bancal !)
tests/test_facturation.py   # vos tests (2 exemples fournis, le reste à écrire)
notebooks/                  # les consignes des TP / TD
.github/workflows/ci.yml    # lance les tests à chaque push
pytest.ini  requirements.txt
```

## Spécification du module de facturation

`calcul_facture(lignes, type_client, code_promo=None)` renvoie le **total TTC** d'une facture.

- `lignes` : liste de tuples `(nom, prix_unitaire_HT, quantité)`.
- `type_client` : `"standard"`, `"fidele"` ou `"pro"`.
- `code_promo` : `None`, `"SOLDES"` ou `"BIENVENUE"`.

Calcul, **dans cet ordre** :

1. **Sous-total HT** = somme de `prix x quantité`.
2. **Remise de volume** sur le sous-total :

   | Sous-total HT | Remise |
   |---|---|
   | moins de 100 EUR | 0 % |
   | de 100 EUR (inclus) à 500 EUR (exclu) | 5 % |
   | 500 EUR et plus | 10 % |

3. **Remise client** (appliquée au montant déjà remisé) : `standard` 0 %, `fidele` 3 %, `pro` 8 %.
4. **Code promo** (sur le montant HT) : `SOLDES` = -15 % ; `BIENVENUE` = -10 EUR, sans jamais descendre sous 0.
5. **Frais de port** : 5,90 EUR HT si le montant HT obtenu est **strictement inférieur à 50 EUR**, sinon offerts.
6. **TVA** de 20 % sur (montant HT + port).
7. **Arrondi** du total TTC au centime (arrondi à l'entier le plus proche, pas troncature).

Erreurs : une `ValueError` est levée si la liste est vide, si un prix est négatif, si une quantité est <= 0, si le type de client est inconnu ou si le code promo est inconnu.

`resume_facture(lignes, type_client, code_promo=None)` renvoie une phrase de la forme
`"Sous-total: 100.0 EUR, remise volume: 5%, total TTC: 114.0 EUR"`.

## Règles de travail

- Résultats attendus des tests : **calculés à la main** d'après cette spécification, jamais recopiés depuis la sortie du programme.
- Un test rouge est une information, pas un échec.
- En refactoring : **un petit pas, les tests, un commit**.
