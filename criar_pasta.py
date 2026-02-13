# "...Novamente nos encontramos, meu pequeno amigo. Finalmente aqui, sinto-me em paz. Duas vezes vi esse mundo, e embora meu serviço possa
#  ter me roubado a primeira experiência, sou grato por poder testemunhar sua beleza novamente." -Quirrel (Hollow Knight)

import os

nome_pasta = "Holandes_voador"

os.makedirs(nome_pasta, exist_ok=True)

arquivo = os.path.join(nome_pasta, 'arquivo.txt')

with open(arquivo, "w", encoding="utf-8") as file:
    file.write("O MUNDO, PARALIZE O TEMPO!!!")