import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# 1. Cargar corpus inicial y limpio
df_inicial = pd.read_csv('corpus_inicial_100.csv', encoding='utf-8')
df_limpio = pd.read_csv('corpus_limpio_100.csv', encoding='utf-8')

# Unir todos los textos de cada corpus en un solo texto
texto_inicial = " ".join(df_inicial['Texto'].dropna().astype(str))
texto_limpio = " ".join(df_limpio['Texto'].dropna().astype(str))

# --- CONFIGURACIÓN DE LA NUBE DE PALABRAS ---
# Usamos exactamente los mismos parámetros para ambas para facilitar la comparación
def generar_nube(texto, titulo, nombre_archivo):
    wc = WordCloud(
        width=800, 
        height=400, 
        background_color='white',
        max_words=100,
        colormap='viridis'
    ).generate(texto)
    
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.title(titulo, fontsize=16, pad=10)
    
    # Guardar como imagen PNG (Entregables 4 y 5)
    plt.savefig(nombre_archivo, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Imagen guardada: {nombre_archivo}")

# 2. Generar Nube del Corpus Inicial (Entregable 4)
generar_nube(texto_inicial, 'Nube de Palabras - Corpus Inicial', 'nube_inicial.png')

# 3. Generar Nube del Corpus Limpio (Entregable 5)
generar_nube(texto_limpio, 'Nube de Palabras - Corpus Limpio', 'nube_limpia.png')

print("\n--- ¡NUBES DE PALABRAS GENERADAS CON ÉXITO! ---")