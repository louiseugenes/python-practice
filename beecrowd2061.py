# -*- coding: utf-8 -*-

# if fechar 1 aba then +2 abas
# if clicar propaganda then -1 aba

def interagirAba(acao: str, numero_inicial: int):
  if acao == "fechou":
    numero_inicial -= 1
    numero_inicial += 2
    total = numero_inicial
    return total
  elif acao == "clicou":
    numero_inicial -= 1
    total = numero_inicial
    return total

inicial_abas, numero_acoes = input().split()

inicial_abas = int(inicial_abas)
numero_acoes = int(numero_acoes)

acoes_list = []

for x in range(numero_acoes):
  acao = input()
  acoes_list.append(acao)

resultado = inicial_abas
for x in range(numero_acoes):
  resultado = interagirAba(acoes_list[x], resultado)

print(resultado)


