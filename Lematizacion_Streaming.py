import pandas as pd
import spacy
from nltk.stem.snowball import SnowballStemmer
from nltk.tokenize import word_tokenize

# Cargar modelos
nlp = spacy.load('es_core_news_sm')
stemmer = SnowballStemmer('spanish')

# 1. Cargar el corpus limpio (400 registros)
df = pd.read_csv('corpus_limpio_100.csv', encoding='utf-8')

# --- A. LEMATIZACIÓN (Entregable 6) ---
print("Generando archivo de Lematización...")
with open('resultado_lematizacion.txt', 'w', encoding='utf-8') as f_lema:
    for _, row in df.iterrows():
        texto = str(row['Texto'])
        doc = nlp(texto)
        
        f_lema.write(f"... {texto}\n")
        for token in doc:
            if token.text.strip():
                f_lema.write(f"{token.text} --> {token.lemma_}\n")
        f_lema.write("\n")

# --- B. DERIVACIÓN / STEMMING (Entregable 7) ---
print("Generando archivo de Stemming...")
with open('resultado_stemming.txt', 'w', encoding='utf-8') as f_stem:
    for _, row in df.iterrows():
        texto = str(row['Texto'])
        tokens = word_tokenize(texto, language='spanish')
        raices = [stemmer.stem(token) for token in tokens if token.strip()]
        
        f_stem.write(f"... Texto original:\n{texto}\n")
        f_stem.write(f"{raices}\n\n")

print("¡Proceso completado con éxito!")
print("Archivos creados: 'resultado_lematizacion.txt' y 'resultado_stemming.txt'")