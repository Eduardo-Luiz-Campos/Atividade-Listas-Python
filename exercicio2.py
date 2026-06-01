#Exercício 2 — Fatiamento (Slicing) de Listas

letras = ['a', 'b', 'c', 'd', 'e', 'f', 'j']

# 1.Extraia os 4 primeiros elementos da lista
print(letras[:4])

# 2. Extraia do 3º ao 7º elemento (inclusive)
print(letras[2:6])

# 3. Extraia os 3 últimos elementos usando slicing
print(letras[-3:])

# 4. Crie uma cópia invertida da lista completa usando slicing
sartel = letras[::-1]
print(sartel)

# 5. Extraia apenas os elementos de índice par (0, 2, 4, ...) usando o passo no slicing
print(letras[::2])
