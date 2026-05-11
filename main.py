# ---------------------------------------------------------
# Imports des dépendences (librairie pandas)
# ---------------------------------------------------------

import pandas as pd

# ---------------------------------------------------------
# Lecture du fichier data.txt comprenant le jeu de données initial
# ---------------------------------------------------------

df = pd.read_csv('data.txt', sep=";", encoding="utf-8-sig")

# ---------------------------------------------------------
# Compléter ce commentaire
# ---------------------------------------------------------

# Converti la date dans le tableur dans un objet pandas datetime
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")

# Conversion des colonnes numériques compléter le code
for col in ["S", "I", "R"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# ---------------------------------------------------------
# Supprime les rows doublons dans le DataFrame df
# ---------------------------------------------------------

nb_doublons = df.duplicated().sum()
df = df.drop_duplicates()

# ---------------------------------------------------------
# 4) CORRECTION DES VALEURS MANQUANTES
# ---------------------------------------------------------

# Calcul les valeurs manquantes (.isna()) dans le DataFrame df
manquantes_avant = df.isna().sum()

# Interpolation linéaire pour S, I, R
df[["S", "I", "R"]] = df[["S", "I", "R"]].interpolate(method="linear")

# Remplacement final des NaN restants par la médiane
df = df.fillna(df.median(numeric_only=True))

# Nombre de valeurs manquantes après
manquantes_apres = df.isna().sum()


# ---------------------------------------------------------
# 5) EXPORT DU FICHIER PROPRE
# ---------------------------------------------------------

df.to_csv("epidemie_propre.csv", sep=";", index=False, encoding="utf-8-sig")

# ---------------------------------------------------------
# 6) RAPPORT QUALITÉ
# ---------------------------------------------------------

with open("rapport_qualite.txt", "w", encoding="utf-8") as f:
    f.write("=== RAPPORT QUALITÉ DES DONNÉES ===\n\n")
    f.write(f'Doublons supprimés :\n{manquantes_avant - manquantes_apres}')

    f.write(f"\n\nValeurs manquantes avant nettoyage : \n{manquantes_avant}\n")

    f.write(f"\nValeurs manquantes après nettoyage : \n{manquantes_apres}\n\n")
    f.write("Colonnes traitées :\n")
    f.write("| date | ")
    f.write("S | ")
    f.write("I | ")
    f.write("R | ")
    f.write("\n\nMéthodes appliquées :\n")
    f.write(" - Suppression des doublons exacts\n")
    f.write(" - Interpolation linéaire des valeurs manquantes (S, I, R)\n")
    f.write(" - Remplacement final des valeurs manquantes restantes par la médiane\n\n")
    f.write("Fichier propre exporté : epidemie_propre.csv\n")

print('Rapport généré avec succès !')