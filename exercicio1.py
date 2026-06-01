#Exercício 1 — Operações Básicas com Listas
frutas = ['maçã','banana', 'laranja', 'uva','melancia']
numeros = [10, 25, 3, 47, 8, 15, 30]

# Imprima o primeiro e o último elemento da lista frutas sem usar índices negativos e depois usando índice negativo.
print('Primeiro: ', frutas[0], ' Último: ', frutas[4]) #Sem negativo
print('Primeiro: ', frutas[0], ' Último: ', frutas[-1]) #Com negativo

# Adicione 'morango' ao final de frutas e insira 'kiwi' na posição 2.
frutas.append('morango')
frutas.insert(1, 'kiwi')


# Remova 'banana' da lista frutas usando o método adequado.
frutas.remove('banana')


# Percorra a lista numeros com um for e imprima apenas os números maiores que 15

for i in numeros:
  if i > 15:
    print(i)

# Imprima a lista numeros em ordem crescente e decrescente (sem modificar a lista original).
print(sorted(frutas))
print(sorted(frutas, reverse=True))