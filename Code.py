import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt

def total_word_count(text):
    return len(text.split())

df = pd.read_csv('airnb.csv')

df['word_counts'] = df['Detail'].apply(total_word_count)

df = df[df['Date'].str.contains('Jun')]


##realizo un analisis de las palabras mas comunes (con esto determine las buzzwords, en conjunto con articulos de internet recomendando buzzwords para usar)
word_counts = Counter(" ".join(df['Detail']).split())

buzzwords= ["Private","Luxury","Cozy","Modern","Romantic","Glamorous","Peaceful","Oasis","Eclectic","Rare","Green","Renovated","Secluded","Contemporary","Love","Lovely"]

most_common_words = word_counts.most_common()

print(most_common_words[0:50])


def count_words(text, words):
    count = sum(1 for word in words if word in text.split())
    return count

def classify_row(count):
    return str(count)
    

df['word_count_buzzwords'] = df['Detail'].apply(lambda x: count_words(x,buzzwords))
df
df['classification'] = df['word_count_buzzwords'].apply(classify_row)


####
df.drop(columns=['word_count_buzzwords'], inplace=True)

# Separar la columna 'Review and rating' en 'rating' y 'reviews'
df[['rating', 'reviews']] = df['Review and rating'].str.extract(r'(\d+\.\d+)\s*\((\d+)\)')

# Convertir las nuevas columnas a los tipos de datos apropiados
df['rating'] = df['rating'].astype(float)
df['reviews'] = df['reviews'].astype(float)

# Plotting
colors = {'0': 'black','1': 'red', '2': 'blue', '3+': 'green'}
plt.figure(figsize=(10, 6))


for category in df['classification'].unique():
    subset = df[df['classification'] == category]
    plt.scatter(subset['word_counts'], subset['reviews'], label=f'Buzzword quantity {category}', color=colors[category])

plt.xlabel('Quantity of words')
plt.ylabel('reviews')
plt.title('Scatter Plot of Ratings by Quantity of words')
handles, labels = plt.gca().get_legend_handles_labels()
by_label = dict(zip(labels, handles))
plt.legend(by_label.values(), by_label.keys())
plt.grid(True)

plt.show()