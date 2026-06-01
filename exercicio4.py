#Exercício 4 — Funções Úteis de Listas
notas = [7.5, 8.0, 6.0, 9.5, 5.5, 8.5, 7.0, 9.0, 6.5, 8.0]
nomes = ['Carlos', 'Ana', 'Bruno', 'Ana', 'Diego', 'Ana', 'Bruno']

#1. Calcule a média das notas usando sum() e len(). Imprima o resultado formatado com 2 casas decimais.
print(f'Média: {(sum(notas) / len(notas)):.2f}')

#2. Encontre a maior e menor nota usando as funções adequadas e mostre quantos alunos estão acima da média.
media= sum(notas) / len(notas)
print(f'Maior: {max(notas)} Menor: {min(notas)}')

print(len([x for x in notas if x > media]))

#3. Conte quantas vezes 'Ana' aparece na lista nomes.
print(nomes.count("Ana"))

#4. Encontre o índice da primeira ocorrência de 'Bruno' em nomes.
print(nomes.index("Bruno"))

#5. Crie uma lista com nomes sem repetição (sem usar set), mantendo a ordem de primeira aparição.
print(list(dict.fromkeys(nomes)))