import matplotlib.pyplot as plt
import pandas as pd

# lire des fichiers

lycees = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    sep=";",
    dtype={"uai": str},
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype={"uai": str})

#  LYCEES


# FILTRES

print("LYCEE DEPART")
print(lycees.shape)

# filtre region NOUVELLE AQUITAINE
lycees_nouvelle_aquitaine = lycees[lycees["code_region"] == 75]
print("LYCEE REGION")
print(lycees_nouvelle_aquitaine.shape)

# filtre année 2025
lycees_nouvelle_aquitaine = lycees_nouvelle_aquitaine[
    lycees_nouvelle_aquitaine["annee"] == 2025
]
print("LYCEE ANNEE")
print(lycees_nouvelle_aquitaine.shape)


# colonnes
lycees_nouvelle_aquitaine = lycees_nouvelle_aquitaine[
    ["uai", "secteur", "taux_men_total", "va_men_total"]
]

# NETTOYGE des valeurs nulles
lycees_nouvelle_aquitaine = lycees_nouvelle_aquitaine.dropna(subset=["va_men_total"])
print("LYCEE SANS LES VIDES")
print(lycees_nouvelle_aquitaine.shape)

# IPS

# FILTRES
print("IPS DEPART")
print(ips.shape)

# filtre region NOUVELLE AQUITAINE

ips_nouvelle_aquitaine = ips[ips["code_region_insee"] == 75]
print("IPS REGION")
print(ips_nouvelle_aquitaine.shape)

# filtre rentrée scolaire 2024-2025
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine[
    ips_nouvelle_aquitaine["rentree_scolaire"] == "2024-2025"
]
print("IPS ANNEE")
print(ips_nouvelle_aquitaine.shape)

# choix des colonnes
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine[["uai", "ips_voie_gt"]]

print("IPS SANS LES VIDES")

# retrait des valeurs nulles
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine.dropna(subset=["ips_voie_gt"])
print(ips_nouvelle_aquitaine.shape)

# MERGE

lycees_ips_na = pd.merge(lycees_nouvelle_aquitaine, ips_nouvelle_aquitaine, on="uai")
print("MERGE LYCEE ET IPS")
print(lycees_ips_na.shape)

# CALCULS

# 5. Calcul et 6. Visualisation
# Par secteur : nombre de lycées, taux de mentions moyen, IPS moyen, valeur ajoutée moyenne
# Corrélation entre l'IPS et le taux de mentions
# Nuage de points : IPS et taux de mentions, une couleur par secteur
# Par tranche d'IPS : taux de mentions moyen de chaque secteur, avec l'effectif de chaque barre


resultats = lycees_ips_na.groupby("secteur").agg(
    nb_lycees=("secteur", "size"),
    tx_mentions_moyen=("taux_men_total", "mean"),
    ips_moyen=("ips_voie_gt", "mean"),
    va_ajoute=("va_men_total", "mean"),
)
print(resultats)


# Corrélation entre l'IPS et le taux de mentions

lycees_ips_cor = round(
    lycees_ips_na["ips_voie_gt"].corr(lycees_ips_na["taux_men_total"]), 2
)

print(f"Corrélation entre l'IPS et le taux de mentions : {lycees_ips_cor}")

# Nuage de points : IPS et taux de mentions, une couleur par secteur

public = lycees_ips_na[lycees_ips_na["secteur"] == "public"]
prive = lycees_ips_na[lycees_ips_na["secteur"] == "privé sous contrat"]


plt_nuage = plt.scatter(prive["ips_voie_gt"], prive["taux_men_total"])
plt.show()
plt_nuage1 = plt.scatter(prive["ips_voie_gt"], prive["taux_men_total"])
plt.show()
