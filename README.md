# Projet IPS:	

**Dans la région Nouvelle Aquitaine, les lycées privés sous contrat font-ils mieux que les lycées publics en 2025 ?**

Dans cette études, nous allons parler de 180 lycées généraux et technologiques de la Nouvelle-Aquitaine, bac 2025 
repartis en :
- 46 lycées privés sous contrat et,
-  134 lycées publics

Pour évaluer le **"mieux"**, on étudie le taux aux de réussite au bac, le taux de mentions ou la valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)

| De quels lycées ? | Mieux en quoi ? | À élèves comparables ? |
|-------------------|-----------------|-------------------------|
| 180 lycées généraux et technologiques de Nouvelle-Aquitaine, bac 2025 | Réussite, mentions ou valeur ajoutée | IPS moyen : 129,19 et 114,51 |

**IPS moyen :** pour les lycées privés sous contrat **129,19** et **114,51** pour les lycées publics

## Les données 

> DEPP
> data.education.gouv.fr:

## la licence :

> Licence Ouverte 2.0

## Les ressources : 

Les ressources sont à copier dans le dossier **'data'** :

**Source "resultats" :**

> fr-en-indicateurs-de-resultat-des-lycees-gt_v2
- Un lycée, une session : secteur, taux de mentions, valeur ajoutée.
- [Page](https://data.education.gouv.fr/explore/dataset/fr-en-indicateurs-de-resultat-des-lycees-gt_v2/)
- [CSV](https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-indicateurs-de-resultat-des-lycees-gt_v2/exports/csv?delimiter=%3B)

**Source "IPS" :**

> fr-en-ips-lycees-ap2023
- Un lycée, une rentrée scolaire : IPS de la voie générale et technologique.
- [Page](https://data.education.gouv.fr/explore/dataset/fr-en-ips-lycees-ap2023/)
- [CSV](https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-ips-lycees-ap2023/exports/csv?delimiter=%3B)

## Installer: 

Dans le terminal de VS Code, installer l'environnement virtuel et importer pandas et matlotlib 
qui se trouve dans le fichier "requirements.txt"

```powershell
uv venv
uv pip install -r requirements.txt
```

## Lancer
Exécuter le script dans le terminal de VS Code	

```powershell
uv run python main.py
```

## Préparation des données 
### filtres sur les données, colonnes retenues, valeurs exclues

- resultats : **session 2025**
- IPS : **rentrée 2024-2025**
- Région : **Nouvelle-Aquitaine** `code_region` (75) / `code_region_insee` (75)
- Valeur ajoutée (IVAL) : [Guide méthodologique IVAL 2025](https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-indicateurs-de-resultat-des-lycees-gt_v2/attachments/guide_methodologique_ival_2025pdf)

### Valeurs exclues

certains lycées ne disposent pas d'une valeur ajoutée (`va_men_total`). Pour cette études, ces lycées ont été exclus.

### Nombre de lycées exclus

- Nombre total de lycées après filtrage : **188**
- Lycées sans valeur ajoutée : **7**
- Lycées conservés : **181**

### Répartition des lycées exclus par secteur

| Secteur | Nombre |
|----------|----------:|
| Privé sous contrat | 6 |
| Public | 1 |
| **Total** | **7** |

### Lycées exclus

| Secteur | uai | Commune |
|----------|----------|----------|
| Privé sous contrat | 0190056H | Argentat-sur-Dordogne |
| Privé sous contrat | 0190083M | Brive-la-Gaillarde |
| Privé sous contrat | 0331590Z | Bordeaux |
| Privé sous contrat | 0640126P | Oloron-Sainte-Marie |
| Privé sous contrat | 0333307R | Pauillac |
| Public | 0861408N | Poitiers |
| Privé sous contrat | 0640127R | Orthez |


### Données exclues : IPS manquant

Pour l'étude, seul l'IPS de la voie générale et technologique (`ips_voie_gt`) est utilisé. Les établissements sans IPS ont été retirés.

### Nombre de lycées exclus (IPS manquant)

- Nombre de lycées après filtrage région et année : **331**
- Lycées sans IPS : **135**
- Lycées conservés : **196**

### Répartition par secteur

| Secteur | Nombre |
|----------|----------:|
| Public | 102 |
| Privé sous contrat | 33 |
| **Total** | **135** |

### Répartition par type de lycée 

*LP : Lycée professionnel, LPO : Lycées polyvalent, LEGT : Lycée générale*

| Type de lycée | Nombre |
|----------|----------:|
| LP | 128 |
| LPO | 5 |
| LEGT | 2 |
| **Total** | **135** |

### Répartition par secteur et par type de lycée

| Secteur | Type | Nombre |
|----------|----------|----------:|
| Public | LP | 100 |
| Public | LPO | 2 |
| Privé sous contrat | LP | 28 |
| Privé sous contrat | LPO | 3 |
| Privé sous contrat | LEGT | 2 |

*La quasi-totalité des lycées exclus sont des **lycées professionnels***
*L'étude porte sur la voie voie générale et technologique par conséquence il n'y a pas d'incidence sur l'étude.*

### Fusion des données

Après la fusion des deux jeux de données sur le code uai :

| Indicateur | Valeur |
|----------|----------:|
| Nombre de lycées étudiés | 180 |


**Nombre de lycées manquants :** 1

**Lycées présents dans resultats mais absents dans IPS** :

> 0332346W LYCEE POLYVALENT PHILIPPE COUSTEAU (A ABSORBE L'UAI 0332835C EN 2025)

## Résultats :

### Résultats par secteur

| Secteur | Nombre de lycées | Taux moyen de mentions (%) | IPS moyen | Valeur ajoutée moyenne |
|----------|----------:|----------:|----------:|----------:|
| Privé sous contrat | 46 | 73,65 | 129,19 | 0,65 |
| Public | 134 | 60,97 | 114,51 | -3,19 |

*IPS moyen : pour les lycées privés sous contrat 129,19 et 114,51 pour les lycées publics*

### Corrélation entre IPS et taux de mentions

| Indicateur | Valeur |
|----------|----------:|
| Corrélation IPS / taux de mentions | 0,65 |

*Cette corrélation positive de **0,65** permet de penser que les lycées ayant un IPS élevé obtiennent généralement un taux de mentions plus élevé.*

### Taux de mentions moyen selon la tranche d'IPS

| Tranche d'IPS | Privé sous contrat | Public |
|----------|----------:|----------:|
| Moins de 110 | - | 54,6 |
| 110 à 125 | 67,6 | 63,3 |
| 125 à 140 | 74,7 | 65,7 |
| Plus de 140 | 87,3 | 81,0 |


*Les lycées privés sous contrat obtiennent des résultats supérieurs dans les tranches 110 à 125 et 125 à 140.*

### Effectifs par tranche d'IPS

| Tranche d'IPS | Privé sous contrat | Public |
|----------|----------:|----------:|
| Moins de 110 | 0 | 41 |
| 110 à 125 | 12 | 81 |
| 125 à 140 | 31 | 11 |
| Plus de 140 | 3 | 1 |

*les nombres de lycées sont très différents entre les secteurs. Dans la tranche supérieure à 140 la comparaison repose*
*sur seulement 3 lycées privés et 1 lycée public.*

### Les figures :

> nuage-ips-mentions.png

![Nuage de points](figures/nuage-ips-mentions.png " IPS et taux de mentions, une couleur par secteur")


> tranches-ips.png

![tranches](figures/tranches-ips.png "Taux de mentions moyen par tranche d'IPS")

## Conclusion :

**Les lycées privés sous contrat*** présentent 
- un IPS moyen de  **129,19** contre **114,51** pour **les lycées publics**.
- un taux de mentions moyen de **73,65 %** contre **60,97 %** pour **les lycées publics**.
- une valeur ajoutée légèrement positive de **+0,65** contre une valeur ajoutée négative de **-3,19** pour **les lycées publics**.

**Les lycées privés sous contrat** semblent obtenir de meilleurs résultats que les **lycées publics** en **2025**. 
Toutefois, les écarts observés reposent parfois sur un faible nombre de lycées et doivent donc être interprétés avec prudence.

