# -*- coding: utf-8 -*-

# 100 folhas de papel
# 33 competidores

# SE 1 competidor = 3 folhas de papel | 33 * 3 = 99 folhas
# SE 1 competidor = 4 folhas | 33 * 4 = 132 folhas (faltariam 32 folhas)

# competidor x folhas x folha_competidor = S (Suficiente) OU N (não suficiente)

def calcularQuantidade (x: int, y: int, z: int):
  totalFolhas = x * z
  if totalFolhas > y:
    return "N"
  return "S"

totalCompetidores, totalFolhas, totaslFolhasPorCompetidor = input().split()

totalCompetidores = int(totalCompetidores)
totalFolhas = int(totalFolhas)
totaslFolhasPorCompetidor = int(totaslFolhasPorCompetidor)

print(calcularQuantidade(totalCompetidores, totalFolhas, totaslFolhasPorCompetidor))
