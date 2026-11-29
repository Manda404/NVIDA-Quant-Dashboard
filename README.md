# NVIDIA Analytics — Market Observatory

**Comprendre la performance de NVIDIA, la comparer au marché et examiner le risque qui l’accompagne.**

NVIDIA Quant Dashboard est une application interactive d’analyse boursière consacrée à
l’action **NVIDIA (NVDA)**. Elle réunit dans une même vue les cours historiques, les
tendances, les rendements et les périodes de baisse. Son objectif : donner du contexte
à la performance, au-delà de la seule évolution du prix.

L’analyse commence par défaut en janvier 2021. La période peut être modifiée dans la
barre latérale ; tous les indicateurs et graphiques s’adaptent à cette sélection.

## Les questions auxquelles répond le dashboard

- **Quelle performance NVIDIA a-t-elle réalisée sur la période choisie ?**
- **Comment cette trajectoire se compare-t-elle à celle du S&P 500 ?**
- **Les gains sont-ils réguliers ou concentrés sur quelques mois ?**
- **Quelle amplitude prennent les variations quotidiennes ?**
- **Quelle baisse a-t-il fallu traverser depuis un sommet ?**

L’interface suit ce parcours en trois parties : une synthèse chiffrée, une comparaison
de performance, puis une exploration du risque. Le thème clair par défaut, le vert des courbes
NVIDIA et les tons rosés des baisses facilitent le repérage des informations.

## 01 · En un regard : les cinq indicateurs

| Indicateur | Ce qu’il mesure | Comment le lire |
|---|---|---|
| **Dernière clôture** | Le dernier cours ajusté disponible, en dollars. | La variation associée compare les deux dernières séances disponibles. Ce n’est pas un cours en temps réel. |
| **Performance cumulée** | La variation entre la première et la dernière clôture de la période. | Elle décrit le résultat sur l’ensemble de la sélection, sans montrer les fluctuations intermédiaires. |
| **Volatilité annualisée** | La dispersion des rendements quotidiens, ramenée à une base annuelle de 252 séances. | Une valeur élevée traduit des mouvements plus amples, à la hausse comme à la baisse. |
| **Ratio de Sharpe** | Un rapport entre rendement annualisé excédentaire et volatilité, avec un taux sans risque fixé à 4 %. | Il met en perspective le rendement obtenu par rapport aux fluctuations observées. Il dépend de la période et des hypothèses de calcul. |
| **Repli maximal** | La plus forte baisse depuis un sommet atteint dans la période sélectionnée. | Il représente la perte maximale entre un sommet et un creux ultérieur, même si le cours a ensuite rebondi. |

## 02 · Performance et référence

### La trajectoire NVIDIA

**Question : comment le cours évolue-t-il et quelle tendance se dessine ?**

Ce graphique présente la clôture ajustée de NVIDIA en dollars. Deux courbes optionnelles
complètent la lecture : la moyenne mobile sur **50 séances** et celle sur **200 séances**.
La première suit une tendance plus récente ; la seconde lisse davantage les variations.

Il permet de repérer les phases de hausse, de consolidation et de baisse, puis de situer
le cours par rapport à ses tendances. Les moyennes mobiles utilisent uniquement les
séances de la période sélectionnée : la courbe à 200 séances apparaît donc une fois
200 observations disponibles.

Ces moyennes résument les prix passés ; elles ne constituent pas une prévision.

### Face au marché

**Question : NVIDIA fait-elle mieux ou moins bien que le S&P 500 ?**

Les deux séries sont ramenées à une **base 100 à leur première date commune**. Cette
normalisation permet de comparer des évolutions relatives malgré des niveaux de prix
très différents.

Une valeur de **150** correspond à une progression de **50 %** depuis cette date de
départ. Si NVIDIA atteint 150 et le S&P 500 atteint 120 à la même date, NVIDIA a gagné
50 %, contre 20 % pour la référence : l’écart est de 30 points de pourcentage.

La comparaison met en évidence les périodes de surperformance et de sous-performance.
Elle ne dit pas, à elle seule, si le risque pris pour obtenir cette performance était
plus élevé. Seules les dates disposant de données pour les deux séries sont retenues.

## 03 · Anatomie du risque

### Le rythme mensuel

**Question : la performance s’accumule-t-elle régulièrement ou par à-coups ?**

Chaque barre représente la variation entre deux dernières clôtures mensuelles disponibles.
Les mois positifs apparaissent en vert, les mois négatifs en rose.

Ce graphique aide à distinguer une progression régulière d’une performance concentrée
sur quelques mois exceptionnels. Il rend aussi visibles les séquences de mois négatifs,
parfois peu perceptibles dans une courbe de prix sur plusieurs années.

Le premier mois de la sélection n’a pas de rendement affiché, faute de clôture du mois
précédent dans les données chargées. Si la sélection se termine en cours de mois, la
dernière barre reflète un **mois partiel**.

### Les mouvements quotidiens

**Question : quels mouvements sont fréquents et quels mouvements sont inhabituels ?**

L’histogramme regroupe les rendements quotidiens par intervalles. L’axe horizontal
indique le rendement en pourcentage ; l’axe vertical compte les séances correspondantes.

Une forte concentration autour de zéro traduit de nombreux mouvements de faible ampleur.
Une distribution plus étalée révèle des variations plus importantes. Les extrémités
montrent les fortes hausses et les fortes baisses observées dans l’échantillon.

Il complète la volatilité en montrant la forme de la distribution. Les fréquences
historiques affichées ne sont pas des probabilités garanties pour les séances futures.

### La distance au sommet

**Question : à quelle profondeur et pendant combien de temps le cours reste-t-il sous un sommet ?**

Le drawdown mesure, à chaque séance, l’écart entre le cours et le plus haut déjà atteint
dans la période. Une valeur de **0 %** correspond à un sommet ; **−20 %** signifie que
le cours se trouve 20 % sous le sommet précédent.

La profondeur des creux montre l’ampleur des baisses. La durée passée sous zéro montre
combien de temps le cours reste sous son précédent sommet. Le point le plus bas de la
courbe correspond au repli maximal affiché parmi les indicateurs.

Le sommet de référence est calculé à partir du début de la sélection : un sommet
antérieur à cette date n’entre pas dans le calcul.

## Une lecture complémentaire des graphiques

Une performance cumulée élevée peut coexister avec des baisses importantes. Pour lire
le dashboard, commencez par la trajectoire du cours, comparez-la au marché, puis
examinez les rendements mensuels, la distribution quotidienne et le drawdown.

Cette lecture croisée permet de décrire à la fois **le résultat**, **le chemin parcouru**
et **les fluctuations subies**. Les chiffres dépendent toujours de la période choisie.

## Données et méthode de calcul

Les données sont téléchargées depuis **Yahoo Finance** via **yfinance 1.6.0** :
`NVDA` pour NVIDIA et `^GSPC` pour le S&P 500. Le téléchargement active
`auto_adjust=True` et les graphiques utilisent la colonne `Close` ainsi ajustée.
La comparaison représente les séries retournées par le fournisseur ; elle ne
reconstitue pas un portefeuille avec dividendes réinvestis pour le S&P 500.

Les calculs du script suivent ces conventions, avec `Pₜ` le cours ajusté à la séance `t` :

| Mesure | Calcul utilisé |
|---|---|
| Rendement quotidien | `rₜ = Pₜ / Pₜ₋₁ − 1` |
| Performance cumulée | `(P_fin / P_début − 1) × 100` |
| Volatilité annualisée | `écart-type(rₜ) × √252` ; affichée en pourcentage |
| Rendement annualisé utilisé dans le Sharpe | `(1 + moyenne(rₜ))^252 − 1` |
| Sharpe affiché | `(rendement annualisé − 0,04) / volatilité annualisée` |
| Drawdown | `(Pₜ / maximum(P₀…Pₜ) − 1) × 100` |

Le rendement annualisé utilisé ici compose la **moyenne quotidienne** : ce n’est pas
le taux de croissance annuel composé calculé entre les deux extrémités de la période.
Le Sharpe affiché doit être interprété selon cette convention. Lorsque la volatilité
est nulle ou non calculable, le ratio est remplacé par un tiret.

Les cours sont mis en cache pendant **15 minutes**. Ils ne sont pas diffusés en temps
réel. La date de fin choisie est **exclue** du téléchargement et la dernière séance
réellement disponible est indiquée en bas du dashboard. Au moins deux séances sont
nécessaires ; sur une période très courte, certaines statistiques ou moyennes mobiles
peuvent rester indisponibles.

## Explorer le dashboard

Le bouton en haut de page permet de basculer entre un **thème sombre** et un
**thème clair**. Les cartes et les graphiques adaptent leurs couleurs. Le choix
est conservé pendant la session lorsque les filtres changent ; une nouvelle
session démarre avec le thème clair.

Dans la barre latérale :

1. Choisir une date de début et une date de fin.
2. Activer ou désactiver les moyennes mobiles à 50 et 200 séances.
3. Survoler les graphiques pour consulter les valeurs détaillées.

Si les données du S&P 500 sont indisponibles, un message remplace la comparaison.
Les autres graphiques restent accessibles lorsque les cours NVIDIA sont disponibles.

## Lancer le projet

Prérequis : **Python 3.12 à 3.14**, **Poetry 2.x** et une connexion Internet.
Depuis le dossier du projet :

```bash
poetry install
poetry run streamlit run nvidia_dashboard.py
```

Ouvrir l’adresse affichée dans le terminal, généralement <http://localhost:8501>.
Le fichier `poetry.lock` fixe les versions pour reproduire l’environnement.

### Une stack ciblée

| Bibliothèque | Rôle dans le projet |
|---|---|
| Streamlit | Interface, filtres, indicateurs et cache des données. |
| yfinance | Téléchargement des historiques de marché. |
| pandas | Alignement des séries, agrégation mensuelle et moyennes mobiles. |
| NumPy | Calculs numériques, notamment l’annualisation de la volatilité. |
| Plotly | Graphiques interactifs et informations au survol. |

Ces cinq bibliothèques sont les seules dépendances directes déclarées. Leurs dépendances
indirectes sont gérées par Poetry ; aucun groupe de développement supplémentaire
n’est installé par le projet.

### Organisation

```text
nvda-quant-dashboard/
├── nvidia_dashboard.py       # Interface, téléchargement et calculs
├── .streamlit/config.toml    # Thème visuel
├── pyproject.toml            # Configuration Poetry et dépendances
├── poetry.lock               # Versions verrouillées
├── .gitignore                # Exclusions Git
└── README.md                 # Présentation et guide de lecture
```

La version précédant la refonte visuelle est conservée **localement** dans
`backups/version_avant_refonte_2026-10-20/`. Ce dossier est exclu de Git. Pour la lancer :

```bash
poetry run streamlit run backups/version_avant_refonte_2026-10-20/nvidia_dashboard.py
```

Le thème actuel s’applique aussi à cette version lorsqu’elle est lancée depuis la
racine du projet. Pour restaurer exactement son apparence initiale, il faut également
désactiver le fichier `.streamlit/config.toml`.

---

**Auteur : Manda Surel** · Un projet de visualisation et d’analyse historique des
marchés. Le dashboard décrit les observations passées ; il ne produit ni prévisions
ni recommandations d’achat ou de vente.
