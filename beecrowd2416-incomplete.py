# -*- coding: utf-8 -*-

# ponbto de termino = local da pista onde termina o percurso de 22 metros

#pista = 12 metros, correr = 22 metros, termino = 10

# termino = ponto de partida e onde termina
# ponto de termino = 0 - 12

# x = Metros que o Leo quer correr
# y = Metros da pista

def validateMeters(x, y):
  x = int(x)
  y = int(y)
  if (x >= 1 and x <= 1000000000) and (y >= 1 and y <= 100):
    return x, y
  return EOFError

def calculateFinal(x, y):
  x = int(x)
  y = int(y)
  if type(x) != int or type(y) != int:
    return EOFError
  result = x - y
  result = int(result)
  return result

def runChallenge():
  x,y = input().split()
  
  x,y = validateMeters(x,y)

  if type(x) != int or type(y) != int:
    return EOFError

  total = calculateFinal(x,y)

  if type(total) != int:
    return EOFError

  return print(total)

runChallenge()
  