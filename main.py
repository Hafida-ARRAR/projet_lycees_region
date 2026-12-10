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

# filtre region NOUVELLE AQUITAINE
region = 75
lycees_nouvelle_aquitaine = lycees[lycees["code_region"] == region]
print(f"✳️ LYCEES - NOMBRE DE LIGNES/COLONNES pour le code région : {region}")
print(lycees_nouvelle_aquitaine.shape)
print("\n")
# filtre année 2025
annee = 2025
lycees_nouvelle_aquitaine = lycees_nouvelle_aquitaine[
    lycees_nouvelle_aquitaine["annee"] == annee
]
print(
    f"✳️ LYCEES - NOMBRE DE LIGNES/COLONNES pour le code région : {region} et l'année {annee}"
)
print(lycees_nouvelle_aquitaine.shape)
print("\n")
# identifier les lignes sans valeur ajouté


lycees_supprimes = lycees_nouvelle_aquitaine[
    lycees_nouvelle_aquitaine["va_men_total"].isna()
]
print("✳️ Absence valeur ajouté 'va_men_total' dans le fichier 'lycees'")
print("\n")
print(f"✳️ Nombre de lycées dont la valeur ajouté est absente: {len(lycees_supprimes)} ")
print("Ces lycées seront écartés de l'étude.")
print("\n")
print(
    f"{lycees_supprimes[['secteur', 'uai', 'libelle_uai', 'libelle_region', 'code_commune', 'libelle_commune']]}"
)
print("\n")
print(lycees_supprimes["secteur"].value_counts())
print("\n")
# selection des colonnes à conserver

lycees_nouvelle_aquitaine = lycees_nouvelle_aquitaine[
    ["uai", "secteur", "taux_men_total", "va_men_total"]
]

# Lycées supprimés par le dropna

lycees_nouvelle_aquitaine = lycees_nouvelle_aquitaine.dropna(subset=["va_men_total"])
print("✳️ Nettoyage de 'lycees")
print(lycees_nouvelle_aquitaine.shape)
print("\n")
# IPS

# filtre region NOUVELLE AQUITAINE

ips_nouvelle_aquitaine = ips[ips["code_region_insee"] == 75]
print("✳️ IPS Code région étudié ", region)
print(ips_nouvelle_aquitaine.shape)
print("\n")
# filtre rentrée scolaire 2024-2025
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine[
    ips_nouvelle_aquitaine["rentree_scolaire"] == "2024-2025"
]
print("✳️ IPS année étudiée pour la région séléctionnée : ", annee)
print(ips_nouvelle_aquitaine.shape)
print("\n")

# Lycée sans IPS ("ips_voie_gt" non renseigné)

ips_absents = ips_nouvelle_aquitaine[ips_nouvelle_aquitaine["ips_voie_gt"].isna()]

print(f"✳️ Lycées sans IPS : {len(ips_absents)}")
print("Ces lycées seront écartés de l'étude.")

print(
    ips_absents[
        [
            "uai",
            "secteur",
            "type_de_lycee",
            "nom_de_la_commune",
            "nom_de_l_etablissement",
        ]
    ]
)

print(
    ips_absents.groupby(["secteur", "type_de_lycee"]).size().reset_index(name="nombre")
)

print(ips_absents.groupby(["secteur"]).size().reset_index(name="nombre"))
print(ips_absents.groupby(["type_de_lycee"]).size().reset_index(name="nombre"))
# choix des colonnes
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine[["uai", "ips_voie_gt"]]

print("✳️ Fichier IPS nettoyé")
print("\n")
# retrait des valeurs nulles
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine.dropna(subset=["ips_voie_gt"])
print(ips_nouvelle_aquitaine.shape)
print("\n")
# MERGE

lycees_ips_na = pd.merge(lycees_nouvelle_aquitaine, ips_nouvelle_aquitaine, on="uai")
print("✳️ Fusion des fichiers LYCEES ET IPS nettoyés")
print(lycees_ips_na.shape)
print("\n")

# CALCULS

# 5. Calcul et 6. Visualisation
# Par secteur : nombre de lycées, taux de mentions moyen, IPS moyen, valeur ajoutée moyenne
# Corrélation entre l'IPS et le taux de mentions
# Nuage de points : IPS et taux de mentions, une couleur par secteur
# Par tranche d'IPS : taux de mentions moyen de chaque secteur, avec l'effectif de chaque barre

print(
    "✳️ Tableau par secteur du nombre de lycées, la moyenne du tx_mention, IPS moyen et va moyenne."
)

par_secteur = (
    lycees_ips_na.groupby("secteur")
    .agg(
        nb_lycees=("secteur", "size"),
        tx_mentions_moyen=("taux_men_total", "mean"),
        ips_moyen=("ips_voie_gt", "mean"),
        va_ajoute=("va_men_total", "mean"),
    )
    .round(2)
)

print(par_secteur)
print("\n")
# Corrélation entre l'IPS et le taux de mentions

lycees_ips_cor = lycees_ips_na["ips_voie_gt"].corr(lycees_ips_na["taux_men_total"])

print(f"✳️ Corrélation entre l'IPS et le taux de mentions : {round(lycees_ips_cor, 2)}")
print("\n")


# Nuage de points : IPS et taux de mentions, une couleur par secteur
# code Hafida

# public = lycees_ips_na[lycees_ips_na["secteur"] == "public"]
# prive = lycees_ips_na[lycees_ips_na["secteur"] == "privé sous contrat"]

# plt.scatter(
#     public["ips_voie_gt"],
#     public["taux_men_total"],
#     color="red",
#     label="Lycées publics",
# )

# plt.scatter(
#     prive["ips_voie_gt"],
#     prive["taux_men_total"],
#     color="green",
#     label="Lycée privés sous contrat",
# )

# plt.xlabel("IPS voie générale et technologique")
# plt.ylabel("Taux de mentions, en %")
# plt.title(
#     "IPS et taux de mentions des lycées publics & privées de la Nouvelle-Aquitaine"
# )
# plt.legend()
# plt.savefig("figures/NA_nuage_IPS_et_mentions.png")

###############################################
# Code donné par Sélim en cours
# Une couleur par secteur, la même dans les deux graphes
couleurs = {"public": "tab:red", "privé sous contrat": "tab:green"}

# 1. Nuage de points : une couleur par secteur
for secteur in ["public", "privé sous contrat"]:
    groupe = lycees_ips_na[lycees_ips_na["secteur"] == secteur]
    plt.scatter(
        groupe["ips_voie_gt"],
        groupe["taux_men_total"],
        label=secteur,
        color=couleurs[secteur],
    )

plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions, en %")
plt.title("IPS et taux de mentions des lycées")
plt.legend()
plt.savefig("figures/nuage-ips-mentions.png")
plt.show()


# # Code Hafi

# # Création des tranches d'IPS

# tranches = []

# for ips in lycees_ips_na["ips_voie_gt"]:
#     if ips < 110:
#         tranches.append("moins de 110")

#     elif ips < 125:
#         tranches.append("110 à 125")

#     elif ips < 140:
#         tranches.append("125 à 140")

#     else:
#         tranches.append("plus de 140")

# lycees_ips_na["tranche_ips"] = tranches

# # Taux de mentions moyen et nbre etablissement

# tx_mentions_moy_nbre_lycees = (
#     lycees_ips_na.groupby(["tranche_ips", "secteur"])
#     .agg(taux_mentions_moyen=("taux_men_total", "mean"), nbre_lycees=("uai", "size"))
#     .round(2)
#     .reset_index()
# )

# print(tx_mentions_moy_nbre_lycees)
# print("\n")

# Code Sélim

# 2. Taux de mentions moyen par tranche d'IPS et par secteur

bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]

lycees_ips_na["tranche"] = pd.cut(
    lycees_ips_na["ips_voie_gt"], bins=bornes, labels=noms
)

moyennes = lycees_ips_na.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()

tableau = moyennes.unstack()
print("✳️ Taux de mentions moyen par tranche d'IPS et par secteur")
print(tableau.round(1))
print(lycees_ips_na.groupby(["tranche", "secteur"], observed=False).size().unstack())

tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
plt.show()
