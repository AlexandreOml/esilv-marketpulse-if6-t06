# Cahier des charges MarketPulse

Version 1, 25/12/2026. L'indice et les deux instruments ont été validés par mail par M. Elanga le 23/12/2026. La répartition des tâches est une proposition que chaque membre confirme en relisant ce document.

## 1. Équipe

Groupe IF6, équipe T06. Le référent est Alexandre Omiel.

Dépôt : [esilv-marketpulse-if6-t06](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06).

| Membre | Compte GitHub | Rôle |
|---|---|---|
| Alexandre Omiel | AlexandreOml | Cadrage, analyse du risque, dashboard complet, intégration |
| Lucas Ye | Luyee74 | Acquisition et nettoyage des données, documentation |
| Nhu | vutrongnhualexandre | Calculs de performance, qualité des données |
| Nicolas Lefrancq | nicolfr7 | CI, dashboard de base, version de remise |

## 2. Question financière

Sur un an, Amazon et Alphabet ont-elles fait mieux que le S&P 500, et au prix de quel risque ?

La performance seule raconte la moitié de l'histoire. Une action peut battre l'indice tout en ayant perdu 30 % en cours de route, et peu d'investisseurs auraient tenu jusqu'au bout. Nous mesurons l'écart avec l'indice, puis le risque pris pour l'obtenir.

Le dashboard s'adresse à des étudiants ou à des investisseurs débutants qui veulent situer une action par rapport à son marché.

## 3. Indice et instruments

| Rôle | Nom | Ticker Yahoo | Cotation |
|---|---|---|---|
| Indice | S&P 500, dividendes réinvestis | `^SP500TR` | États-Unis |
| Instrument A | Amazon | `AMZN` | NASDAQ |
| Instrument B | Alphabet, classe A | `GOOGL` | NASDAQ |

Amazon et Alphabet font toutes les deux partie du S&P 500. Elles se concurrencent dans le cloud et la publicité, sont cotées en dollars et suivent le même calendrier de bourse que l'indice.

Nous avons préféré `^SP500TR` au `^GSPC` habituel à cause des dividendes. Les cours ajustés des actions en tiennent compte alors que `^GSPC` les ignore, ce qui avantagerait un peu les actions.

## 4. Données

Les cours viennent de Yahoo Finance avec la bibliothèque `yfinance`, sans identifiant. Bloomberg n'est pas utilisé. Nous prenons les cours de clôture journaliers, ajustés des splits et des dividendes. Le dashboard affiche un an par défaut et peut remonter jusqu'à cinq ans. La séance du jour est exclue, car elle peut être encore en cours.

Les jours non cotés n'apparaissent pas dans les données et nous n'inventons aucun cours pour les remplir. Quand il manque une valeur pour une des séries, ou qu'elle est invalide, la date est retirée des trois. Le rapport de qualité indique combien de dates ont été retirées.

Un extrait enregistré dans le dépôt permet de lancer l'application sans internet. Le dashboard affiche alors « DONNÉES D'EXEMPLE ».

## 5. Indicateurs

| Indicateur | Calcul |
|---|---|
| Rendement journalier | cours du jour / cours de la veille − 1 |
| Performance cumulée | dernier cours / premier cours − 1 |
| Base 100 | cours / premier cours × 100 |
| Écart avec l'indice | performance de l'action − performance de l'indice, en points |
| Volatilité annualisée | écart-type des rendements journaliers × √252 |
| Drawdown maximal | plus forte baisse depuis un plus haut de la période |
| Bêta | covariance avec l'indice / variance de l'indice |
| Corrélation | corrélation des rendements journaliers avec l'indice |

Les quatre premiers sont demandés par le sujet. Les quatre autres sont facultatifs et répondent à la partie risque de notre question. Nous comptons 252 séances par an. Sur trois mois il n'y a qu'environ 65 séances, les indicateurs de risque sont à lire avec prudence.

## 6. Dashboard

Une seule page. En haut, le titre, la source des données et les filtres. Au milieu, une carte par série avec sa performance et son écart avec l'indice, suivie du graphique. En bas, les dates, les unités, le tableau de risque et le rapport de qualité.

L'utilisateur choisit la période (3 mois, 6 mois, 1 an, 3 ans ou 5 ans) et la vue du graphique (base 100, écart avec l'indice, rendements journaliers ou drawdown). Si Yahoo Finance ne répond pas ou si une série manque, un message l'explique.

## 7. Architecture

| Dossier | Contenu |
|---|---|
| `src/data` | Téléchargement, nettoyage, qualité |
| `src/analytics` | Performance et risque |
| `src/app` | Dashboard Dash |
| `scripts` | Installation, lancement, contrôles |
| `tests` | Tests, sans connexion |
| `.github/workflows` | CI |

## 8. Limites

Yahoo Finance peut tomber en panne ou changer sans prévenir, d'où l'extrait hors ligne. Le niveau de `^SP500TR` est différent de celui du S&P 500 cité dans la presse, le dashboard le précise. Les performances passées ne prédisent pas les suivantes.

Nous ne faisons ni temps réel, ni prévision, ni conseil en investissement, ni déploiement en ligne. Le ratio de Sharpe est laissé de côté parce qu'il demande de choisir un taux sans risque.

## 9. Backlog

Les critères d'acceptation sont dans chaque Issue.
Les Pull Requests associées permettent de retrouver les contributions et les reviews.

| Issue | Sujet | Jalon | Développeur | Reviewer | Pull Requests |
|---|---|---|---|---|---|
| [#1](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/1) | Cadrer le projet et initialiser le dépôt | M0-M1 | Alexandre | Nicolas | [#13](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/13) |
| [#2](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/2) | Mettre en place la CI | M1 | Nicolas | Nhu | [#15](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/15) |
| [#3](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/3) | Charger et nettoyer les trois séries | M2 | Lucas | Alexandre | [#16](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/16) |
| [#4](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/4) | Comparer deux instruments à l'indice | M2 | Nhu | Lucas | [#17](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/17), [#19](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/19) |
| [#5](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/5) | Tester le téléchargement Yahoo sans connexion | M2 | Lucas | Nhu | [#21](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/21) |
| [#6](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/6) | Produire un rapport de qualité des données | M2 | Nhu | Nicolas | [#18](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/18) |
| [#7](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/7) | Calculer les indicateurs de risque | M2 | Alexandre | Lucas | [#14](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/14) |
| [#8](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/8) | Afficher le dashboard de base | M3 | Nicolas | Alexandre | [#20](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/20) |
| [#9](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/9) | Ajouter rendements, risque et qualité au dashboard | M3 | Alexandre | Nicolas | [#22](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/22) |
| [#10](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/10) | Tester les interactions du dashboard | M3 | Alexandre | Nhu | [#23](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/23) |
| [#11](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/11) | Documenter et vérifier un clone propre | M4 | Lucas | Nhu | [#24](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/24) |
| [#12](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/issues/12) | Publier la version de remise | M4 | Nicolas | Alexandre | [#25](https://github.com/AlexandreOml/esilv-marketpulse-if6-t06/pull/25)

## 10. Lancement et tests

```bash
bash scripts/setup.sh
bash scripts/run.sh
bash scripts/run.sh --sample
bash scripts/check.sh
```

`run.sh` lance le dashboard. L'option `--sample` sert à travailler sans internet. `check.sh` lance Ruff et pytest, comme la CI.
