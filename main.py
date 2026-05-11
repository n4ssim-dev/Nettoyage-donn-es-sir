# ---------------------------------------------------------
# Imports des dépendences (librairie pandas)
# ---------------------------------------------------------

import pandas as pd
import numpy as np

# ---------------------------------------------------------
# Lecture du fichier data.txt comprenant le jeu de données initial
# ---------------------------------------------------------

df = pd.read_csv('data.txt', sep=";", encoding="utf-8-sig")

# ---------------------------------------------------------
# Compléter ce commentaire
# ---------------------------------------------------------

# Converti la date dans le tableur dans un objet pandas datetime
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")
# Remplace la valeur datetime invalide (j=32) en 31
# df['date'] = df['date'].clip(upper=pd.Timestamp('31/01/2024'))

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
manquantes_avant = df.isna().sum().sum()

# Interpolation linéaire pour S, I, R
df[["S", "I", "R"]] = df[["S", "I", "R"]].interpolate(method="linear")

# Remplacement final des NaN restants par la médiane
df = df.fillna(df.median(numeric_only=True))

# Nombre de valeurs manquantes après
manquantes_apres = df.isna().sum().sum()


# ---------------------------------------------------------
# 5) EXPORT DU FICHIER PROPRE
# ---------------------------------------------------------

df.to_csv("epidemie_propre.csv", sep=";", index=False, encoding="utf-8-sig")

# ---------------------------------------------------------
# 7) Bonus : JOUR MAX
# ---------------------------------------------------------

def JourPicInfection():
    # Le pic I n'est pas cohérent (5000)
    # Enregistre la pic value(i(jour)) si elle n'excède pas (i(jour) > 1.2 x moyenne(I des 3 jours précédents))
    cp_df = df.copy()

    # Cible le jour avec la valeur I maximum (5000)
    day_max_idx = cp_df['I'].idxmax()
    day_max_loc = cp_df.index.get_loc(day_max_idx)

    # Si la location du jour max a un Index > 3, on sélectionne les 3précédents
    # Si la moyenne des 3 jours précedents x 1.2 est inférieur au jour max, jmax est supprimé
    # L'index du jour max cohérent est renvoyé
    if day_max_loc >= 3:
        mean_prev_3 = cp_df['I'].iloc[day_max_loc - 3 : day_max_loc].mean()
        if cp_df.loc[day_max_idx, 'I'] > 1.2 * mean_prev_3:
            cp_df = cp_df.drop(index=day_max_idx)
            day_max_idx = cp_df['I'].idxmax()

    return day_max_idx

jour_max = JourPicInfection()
print(f"Le pic d`infection est le {jour_max}ème jour.");

# ---------------------------------------------------------
# 6) RAPPORT QUALITÉ
# ---------------------------------------------------------

with open("rapport_qualite.txt", "w", encoding="utf-8") as f:
    f.write("=== RAPPORT QUALITÉ DES DONNÉES ===\n\n")
    f.write(f'Doublons supprimés : {manquantes_avant - manquantes_apres}')

    f.write(f"\n\nValeurs manquantes avant nettoyage : {manquantes_avant}\n")

    f.write(f"\nValeurs manquantes après nettoyage : {manquantes_apres}\n")
    f.write(f"\nJour du pic d'infection(I) où elle est à sa valeur maximal : {jour_max}\n\n")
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