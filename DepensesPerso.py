import pandas as pd

# 1️⃣ Créer un DataFrame avec les dépenses de la semaine
data = {
    'Jour': ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche'],
    'Catégorie': ['Alimentation', 'Transport', 'Alimentation', 'Loisirs', 'Transport', 'Alimentation', 'Loisirs'],
    'Montant': [12.5, 5.0, 20.0, 15.0, 7.5, 10.0, 25.0]
}

df = pd.DataFrame(data)
print("📋 Dépenses de la semaine :")
print(df)

# 2️⃣ Calculer la somme des dépenses par catégorie
somme_par_categorie = df.groupby('Catégorie')['Montant'].sum()
print("\n💰 Somme des dépenses par catégorie :")
print(somme_par_categorie)
