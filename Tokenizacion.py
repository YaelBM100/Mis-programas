import nltk
from nltk.tokenize import *
nltk.download('punkt')
nltk.download('punkt_tab')

texto = '''
Reformar la Ley Federal del Trabajo es una ocurrencia el 25-02-2022, que no deja de ser una declaración local.
Comentó el presidente, ante la propuesta de la fracción del PRI para que el COVID19 sea considerado riesgo de trabajo.
Muchas personas viajaron fuera de Colombia para ponerse la vacuna contra Covid19 y el certificado digital de vacunación no los cubre.
'''

sentencias = sent_tokenize(texto)
print(sentencias)

for sentencia in sentencias:
    print(sentencia)
    print(word_tokenize(sentencia))
    print(wordpunct_tokenize(texto))
    print("\n")