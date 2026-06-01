#Exercício 5 — Listas Aninhadas (Matrizes)
# Tabela de notas: cada sublista = [nome, nota1, nota2, nota3]
turma = [
  ['Alice', 8.0, 7.5, 9.0],
  ['Bruno', 6.5, 7.0, 8.0],
  ['Carla', 9.5, 9.0, 9.5],
  ['Diego', 5.0, 6.0, 5.5],
  ['Elena', 7.0, 8.5, 7.5],
]

#1. Imprima o nome e a média de cada aluno, calculando a média das 3 notas.
medias = []
for i in turma:
  media = sum(i[-3:]) / 3
  medias.append((i[0], round(media,2)))

print(medias)

#2. Encontre e imprima o nome do aluno com maior média.
print( max([i for i in medias]) )

#3. Imprima a lista de alunos aprovados (média >= 6.0) e reprovados.
aprovados = [i for i in medias if i[1] >= 6.0]
reprovados = [i for i in medias if not i[1] >= 6.0]
print(aprovados)
print(reprovados)

#4. Calcule a média geral da turma (média de todas as médias individuais).
mediaGeral = sum(i[1] for i in medias) / len(turma)
print(f'{mediaGeral:.2f}')

#5. Adicione um novo aluno Felipe com notas 8.0, 7.5, 8.5 e re-imprima o ranking da turma em ordem decrescente de média.
turma.append(['Felipe', 8.0, 7.5, 8.5])

medias = []
for i in turma:
  media = sum(i[-3:]) / 3
  medias.append((i[0], round(media,2)))

rankTurma = sorted(medias, key=lambda x: x[1], reverse=True)
print(rankTurma)
