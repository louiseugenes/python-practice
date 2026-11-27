# -*- coding: utf-8 -*-

number = int(input())
x = 1

while (x != 0):
  if (number % x == 0):
    print(x)
  elif (x > number):
    x = 0
    break
  x += 1