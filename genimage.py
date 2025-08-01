import png
import random

def wrapAt(l: list[int], i: int):
  while(i < 0): i += len(l)
  while(i >= len(l)): i -= len(l)
  return l[i]

def automata(l: list[int]):
  result = l.copy()
  def invi(x: int):
    return (x+1)%2
  for i in range(len(l)):
    x = 0
    x = x | wrapAt(l, i+1)
    # x = x ^ wrapAt(l, i-1)
    x = x & wrapAt(l, i-2)
    x = x ^ wrapAt(l, i+2)
    # x = x ^ wrapAt(l, i-3)
    x = x ^ wrapAt(l, i+3)
    # x = x ^ wrapAt(l, i-4)
    # x = x ^ wrapAt(l, i+4)
    # x = x ^ wrapAt(l, i-5) 
    # x = x ^ wrapAt(l, i+5)
    result[i] = invi(x)
  return result

width = 1280
height = 720

automataList = [(1 if i%47 == 0 else 0) for i in range(width)]

img = []
for i in range(height):
  automataList = automata(automataList)
  img = img + [automataList]

img = list(map(lambda x: list(map(lambda y: y*255, x)), img))

png.from_array(img, "L").save("test.png")