# Projet IPS:	

Dans la région Nouvelle Aquitaine, les lycées privés font-ils mieux que les lycées publics en 2025 ?

De quels lycées parle-t-on ?

Les 180 lycées généraux et technologiques de la Nouvelle-Aquitaine, bac 2025 : 46 privés sous contrat, 134 publics
Mieux en quoi ?

Taux de réussite au bac, taux de mentions ou valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)

L'exemple suit le taux de mentions
À élèves comparables ?

IPS moyen : 129.19  dans les lycées privés sous contrat, 114.51 dans les lycées public
de quels lycées parle-t-on ?
mieux en quoi ?
à élèves comparables ?
Recenser les deux jeux : source, session ou rentrée, licence, date de téléchargement

## Les données:



> DEPP, data.education.gouv.fr

la licence :

> Licence Ouverte 2.0


fichier à copier dans le dossier 'data' :
-----------------------------------------

> 

> 

## Installer: 


Dans le terminal de VS Code, installer l'environnement virtuel et pandas 
```
uv venv
uv pip install -r requirements.txt
```

## puis lancer le script dans le terminal de VS Code	
```
uv run python main.py
```
## Résultat :

LYCEE REGION
(2607, 88)
LYCEE ANNEE
(188, 88)
LYCEE SANS LES VIDES
(181, 4)
IPS DEPART
(10905, 48)
IPS REGION
(989, 48)
IPS ANNEE
(331, 48)
IPS SANS LES VIDES
(196, 2)
MERGE LYCEE ET IPS
(180, 5)
                    nb_lycees  tx_mentions_moyen  ips_moyen  va_ajoute
secteur
privé sous contrat         46              73.65     129.19       0.65
public                    134              60.97     114.51      -3.19
Corrélation entre l'IPS et le taux de mentions : 0.65
    tranche_ips             secteur  taux_mentions_moyen  nbre_lycees
0     110 à 125  privé sous contrat                67.58           12
1     110 à 125              public                63.20           80
2     125 à 140  privé sous contrat                74.68           31
3     125 à 140              public                66.25           12
4  moins de 110              public                54.59           41
5   plus de 140  privé sous contrat                87.33            3
6   plus de 140              public                81.00            1