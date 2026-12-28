# MarketPulse

Projet final du cours Python, Git et Linux (ESILV, groupe IF6, équipe T06).

MarketPulse compare Amazon et Alphabet au S&P 500 sur une même période. Le dashboard montre quelle action a battu l'indice et quel risque il fallait accepter pour ça.

Le cadrage complet est dans [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).

## Installation

Il faut Git et Python 3.12 ou plus récent, sous Linux, macOS ou Codespaces.

```bash
git clone https://github.com/AlexandreOml/esilv-marketpulse-if6-t06.git
cd esilv-marketpulse-if6-t06
bash scripts/setup.sh
```

Le script crée un environnement `.venv` et y installe les dépendances de `requirements.txt`.

## Lancer le dashboard

```bash
bash scripts/run.sh
```

Ouvrir ensuite http://127.0.0.1:8050 dans le navigateur. `Ctrl+C` dans le terminal arrête le dashboard.

Sans internet, on peut utiliser les cours enregistrés dans le dépôt :

```bash
bash scripts/run.sh --sample
```

La page affiche alors « DONNÉES D'EXEMPLE ». Si Yahoo Finance ne répond pas, le dashboard utilise aussi ces cours et indique la raison.

## Contenu du dashboard

- Période au choix : 3 mois, 6 mois, 1 an, 3 ans ou 5 ans.
- Graphique au choix : base 100, écart avec l'indice, rendements journaliers ou drawdown.
- Une carte par série avec sa performance et son écart avec l'indice.
- Un tableau de risque : volatilité, drawdown maximal, bêta et corrélation.
- Un rapport de qualité des données.

## Lancer les contrôles

```bash
bash scripts/check.sh
```

Le script lance Ruff et pytest, comme la CI. Les tests fonctionnent sans connexion.

## Source des données

Les cours viennent de Yahoo Finance avec la bibliothèque `yfinance`, sans identifiant.

| Série | Ticker |
|---|---|
| S&P 500, dividendes réinvestis | `^SP500TR` |
| Amazon | `AMZN` |
| Alphabet, classe A | `GOOGL` |

Ce sont des cours de clôture journaliers sur cinq ans, ajustés des splits et des dividendes. La séance du jour est exclue. Si un cours manque ou est invalide, la date est retirée pour les trois séries.

Les cours hors ligne sont dans `data/sample_prices.csv` et vont du 28/12/2021 au 24/12/2026.

## Limites

- Yahoo Finance peut tomber en panne ou changer sans prévenir.
- Les cours hors ligne ne se mettent pas à jour.
- Le niveau de `^SP500TR` est différent de celui du S&P 500 cité dans la presse.
- Sur trois mois, il y a peu de séances : les indicateurs de risque sont à lire avec prudence.
- Les performances passées ne prédisent pas les suivantes. Ce projet n'est pas un conseil en investissement.

## Conclusion

Sur un an, du 24/12/2025 au 24/12/2026, seule Amazon a battu l'indice :

| Série | Performance | Écart avec l'indice | Volatilité annualisée | Drawdown maximal |
|---|---|---|---|---|
| S&P 500 | +8,45 % | – | 15,8 % | −11,6 % |
| Amazon | +18,00 % | +9,55 points | 35,0 % | −19,6 % |
| Alphabet | −6,49 % | −14,94 points | 34,9 % | −34,7 % |

Les deux actions ont été plus de deux fois plus volatiles que l'indice. Pour Amazon, ce risque a été récompensé. Pour Alphabet, il ne l'a pas été : l'action a perdu de la valeur et a connu la plus forte baisse des trois.

Ces chiffres viennent des cours hors ligne. Ils changent avec la période choisie et les cours du jour.
