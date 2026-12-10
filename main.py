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
print("LYCEE A SUPPRIMER : ")
lycees_supprimes = lycees_nouvelle_aquitaine[
    lycees_nouvelle_aquitaine["va_men_total"].isna()
]

print(len(lycees_supprimes))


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


resultats = (
    lycees_ips_na.groupby("secteur")
    .agg(
        nb_lycees=("secteur", "size"),
        tx_mentions_moyen=("taux_men_total", "mean"),
        ips_moyen=("ips_voie_gt", "mean"),
        va_ajoute=("va_men_total", "mean"),
    )
    .round(2)
)

print(resultats)

# Corrélation entre l'IPS et le taux de mentions

lycees_ips_cor = lycees_ips_na["ips_voie_gt"].corr(lycees_ips_na["taux_men_total"])

print(f"Corrélation entre l'IPS et le taux de mentions : {round(lycees_ips_cor, 2)}")

# Nuage de points : IPS et taux de mentions, une couleur par secteur

public = lycees_ips_na[lycees_ips_na["secteur"] == "public"]
prive = lycees_ips_na[lycees_ips_na["secteur"] == "privé sous contrat"]

plt.scatter(
    public["ips_voie_gt"],
    public["taux_men_total"],
    color="red",
    label="Lycées publics",
)

plt.scatter(
    prive["ips_voie_gt"],
    prive["taux_men_total"],
    color="green",
    label="Lycée privés sous contrat",
)

plt.xlabel("IPS voie générale et technologique")
plt.ylabel("Taux de mentions (%)")
plt.title(
    "IPS et taux de mentions des lycées publics & privées de la Nouvelle-Aquitaine"
)
plt.legend()
plt.show()
# plt.savefig("figures/NA_PS et taux de mentions.png")


# Création des tranches d'IPS

tranches = []

for ips in lycees_ips_na["ips_voie_gt"]:
    if ips < 110:
        tranches.append("moins de 110")

    elif ips < 125:
        tranches.append("110 à 125")

    elif ips < 140:
        tranches.append("125 à 140")

    else:
        tranches.append("plus de 140")

lycees_ips_na["tranche_ips"] = tranches

# Taux de mentions moyen et nbre etablissement

tx_mentions_moy_nbre_lycees = (
    lycees_ips_na.groupby(["tranche_ips", "secteur"])
    .agg(taux_mentions_moyen=("taux_men_total", "mean"), nbre_lycees=("uai", "size"))
    .round(2)
    .reset_index()
)

print(tx_mentions_moy_nbre_lycees)


# graphe
