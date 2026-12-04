import pandas as pd
import matplotlib.pyplot as plt
import glob


dateien = glob.glob("irish_census/data/1926/*.csv")

daten = []

for datei in dateien:
    df_temp = pd.read_csv(datei, low_memory=False)
    daten.append(df_temp)

# Alle Dateien zusammenführen
df = pd.concat(daten, ignore_index=True)

print("Gesamte Personeneinträge:", len(df))

# Spalten anzeigen
print(df.columns)



# Frage 1: Anteil der weiblichen Haushaltsvorstände
female_heads = 0
total_heads = 0

for index, row in df.iterrows():

    if str(row["relationship_to_head"]).strip().lower() == "head":
        total_heads +=1

        if row["updated_sex"] == "F":
            female_heads +=1

percentage = (female_heads / total_heads) *100
male_heads = total_heads - female_heads

print("Alle Haushaltsvorstände:", total_heads)
print("Weibliche Haushaltsvorstände:", female_heads)
print("Männliche Haushaltsvorstände:", male_heads)
print("Anteil weiblicher Haushaltsvorstände:", percentage, "%")


#Frage2: Wie viele der weiblichen Haushaltsvorständen sind verwitwed?
female_heads_widowed = 0

for index, row in df.iterrows():

    if str(row["relationship_to_head"]).strip().lower() == "head" and row["updated_sex"] == "F" and row["updated_marriage"] == "Widow":
            female_heads_widowed +=1

percentage_w = (female_heads_widowed / female_heads) *100
not_widowed = (female_heads - female_heads_widowed)

print("Verwitwete Haushaltsvorstände:", female_heads_widowed)
print("Nicht verwitwete Haushaltsvorstände:", not_widowed)
print("Anteil verwitweter Haushaltsvorstände:", percentage_w, "%")


#Frage3: Was ist das durchschnittliche Alter der weiblichen Haushaltsvorstände?
alter = []

for index, row in df.iterrows():

    if str(row["relationship_to_head"]).strip().lower() == "head" and row["updated_sex"] == "F":

        if pd.notna(row["updated_age"]):
            alter.append(row["updated_age"])

durchschnittsalter = sum(alter) / len(alter)

print("Durchschnittsalter weiblicher Haushaltsvorstände:", durchschnittsalter)


#Visualisierung 1 Anteil weibl Haushaltsvorstände
labels = ["Weibliche Haushaltsvorstände", "Männliche Haushaltsvorstände"]
werte = [female_heads, male_heads]
farben_1 = ["#477A57", "#34495E"]

plt.figure(figsize=(7, 7))

plt.pie(
    werte,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90,
    colors=farben_1
)

plt.title("Anteil weiblicher und männlicher Haushaltsvorstände (1926)")
plt.show()

#Visualisierung2 Anteil verwitweter Haushaltsvorstände
labels = ["Verwitwet", "Nicht verwitwet"]
werte = [female_heads_widowed, not_widowed]
farben_2 = ["#6B8E75", "#477A57"]

plt.figure(figsize=(7, 7))

plt.pie(
    werte,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90,
    colors=farben_2
)

plt.title("Familienstand weiblicher Haushaltsvorstände (1926)")
plt.show()