import matplotlib.pyplot as plt
import pandas as pd

# lire des fichiers

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    sep=";",
    dtype={"uai": str},
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype={"uai": str})

#  resultats

# FILTRES

# filtre region NOUVELLE AQUITAINE
region = 75
resultats_nouvelle_aquitaine = resultats[resultats["code_region"] == region]
print(f"✳️ resultats - NOMBRE DE LIGNES/COLONNES pour le code région : {region}")
print(resultats_nouvelle_aquitaine.shape)
print("\n")
# filtre année 2025
annee = 2025
resultats_nouvelle_aquitaine = resultats_nouvelle_aquitaine[
    resultats_nouvelle_aquitaine["annee"] == annee
]
print(
    f"✳️ resultats - NOMBRE DE LIGNES/COLONNES pour le code région : {region} et l'année {annee}"
)
print(resultats_nouvelle_aquitaine.shape)
print("\n")
# identifier les lignes sans valeur ajouté


resultats_supprimes = resultats_nouvelle_aquitaine[
    resultats_nouvelle_aquitaine["va_men_total"].isna()
]
print("✳️ Absence valeur ajouté 'va_men_total' dans le fichier 'resultats'")
print("\n")
print(
    f"✳️ Nombre de lycées dont la valeur ajouté est absente: {len(resultats_supprimes)} "
)
print("Ces lycées seront écartés de l'étude.")
print("\n")
print(
    f"{resultats_supprimes[['secteur', 'uai', 'libelle_uai', 'libelle_region', 'code_commune', 'libelle_commune']]}"
)
print("\n")
print(resultats_supprimes["secteur"].value_counts())
print("\n")
# selection des colonnes à conserver

resultats_nouvelle_aquitaine = resultats_nouvelle_aquitaine[
    ["uai", "secteur", "taux_men_total", "va_men_total"]
]

# Lycées supprimés par le dropna

resultats_nouvelle_aquitaine = resultats_nouvelle_aquitaine.dropna(
    subset=["va_men_total"]
)
print("✳️ Nettoyage de 'resultats")
print(resultats_nouvelle_aquitaine.shape)
print("\n")
# IPS

# filtre region NOUVELLE AQUITAINE

rentree = "2024-2025"
ips_nouvelle_aquitaine = ips[ips["code_region_insee"] == region]
print("✳️ IPS Code région étudié ", region)
print(ips_nouvelle_aquitaine.shape)
print("\n")

# filtre rentrée scolaire 2024-2025
ips_nouvelle_aquitaine = ips_nouvelle_aquitaine[
    ips_nouvelle_aquitaine["rentree_scolaire"] == rentree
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

##########################################

# Vérifier les UAI présents dans chaque fichier nettoyé
uai_ips = set(ips_nouvelle_aquitaine["uai"])
uai_resultats = set(resultats_nouvelle_aquitaine["uai"])

print("✳️Lycées présents dans resultats mais absents dans IPS")
print("\n")
manquants_resultats = uai_resultats - uai_ips

print("Nombre de lycées manquants :", len(manquants_resultats))
print("\n")
# Affichage détaillé

if manquants_resultats:
    ips_region_annee = ips[
        (ips["code_region_insee"] == region) & (ips["rentree_scolaire"] == rentree)
    ]
    print("\nLycées présents dans resultats mais absents dans IPS :")
    resultats_manquants = ips_region_annee[
        ips_region_annee["uai"].isin(manquants_resultats)
    ][["uai", "nom_de_l_etablissement"]]

    print("\n")
    print(
        resultats_manquants.to_string(
            index=False,
            header=False,
        ),
    )
################################################

# MERGE resultats et IPS

resultats_ips_na = pd.merge(
    resultats_nouvelle_aquitaine, ips_nouvelle_aquitaine, on="uai"
)
print("✳️ Fusion des fichiers resultats ET IPS nettoyés")
print("\n")
print(resultats_ips_na.shape)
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
    resultats_ips_na.groupby("secteur")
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

resultats_ips_cor = resultats_ips_na["ips_voie_gt"].corr(
    resultats_ips_na["taux_men_total"]
)

print(
    f"✳️ Corrélation entre l'IPS et le taux de mentions : {round(resultats_ips_cor, 2)}"
)
print("\n")


# Nuage de points : IPS et taux de mentions, une couleur par secteur
# code Hafida

# public = resultats_ips_na[resultats_ips_na["secteur"] == "public"]
# prive = resultats_ips_na[resultats_ips_na["secteur"] == "privé sous contrat"]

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
    groupe = resultats_ips_na[resultats_ips_na["secteur"] == secteur]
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

# for ips in resultats_ips_na["ips_voie_gt"]:
#     if ips < 110:
#         tranches.append("moins de 110")

#     elif ips < 125:
#         tranches.append("110 à 125")

#     elif ips < 140:
#         tranches.append("125 à 140")

#     else:
#         tranches.append("plus de 140")

# resultats_ips_na["tranche_ips"] = tranches

# # Taux de mentions moyen et nbre etablissement

# tx_mentions_moy_nbre_resultats = (
#     resultats_ips_na.groupby(["tranche_ips", "secteur"])
#     .agg(taux_mentions_moyen=("taux_men_total", "mean"), nbre_resultats=("uai", "size"))
#     .round(2)
#     .reset_index()
# )

# print(tx_mentions_moy_nbre_resultats)
# print("\n")

# Code Sélim

# 2. Taux de mentions moyen par tranche d'IPS et par secteur

bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]

resultats_ips_na["tranche"] = pd.cut(
    resultats_ips_na["ips_voie_gt"], bins=bornes, labels=noms
)

moyennes = resultats_ips_na.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()

tableau = moyennes.unstack()
print("\n")
print("✳️ Taux de mentions moyen par tranche d'IPS et par secteur")
print(tableau.round(1))
print(resultats_ips_na.groupby(["tranche", "secteur"], observed=False).size().unstack())
print("\n")
tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])
plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.savefig("figures/tranches-ips.png")
plt.show()
