import random
from functools import reduce

class Word:
  def __init__(self, word: str):
    self.word = word
    self.xPos = 0
    self.yPos = 0
    self.isVertical = False
  def __str__(self):
    return self.word
  def __len__(self):
    return len(self.word)
  def __getitem__(self, key):
    return self.word[key]
  def GetWidth(self):
    if(self.isVertical):
      return 1
    else:
      return len(self.word)
  def GetHeight(self):
    if(self.isVertical):
      return len(self.word)
    else:
      return 1
  def SetPosition(self, x: int, y: int):
    self.xPos = x
    self.yPos = y
  def SetVertical(self, vertical: bool):
    self.isVertical = vertical
  def GridGet(self, x: int, y: int):
    if(self.isVertical):
      if(y-self.yPos < 0 or y-self.yPos >= len(self.word) or x != self.xPos):
        return "_"
      return self.word[y-self.yPos]
    else:
      if(x-self.xPos < 0 or x-self.xPos >= len(self.word) or y != self.yPos):
        return "_"
      return self.word[x-self.xPos]

wordsToSet = [
    Word("ANTIDISESTABLISHMENTARIANISM"),
    Word("SUPERCALIFRAGILISTICEXPIALIDOCIOUS"),
    Word("PNEUMONOULTRAMICROSCOPICSILICOVOLCANOCONIOSIS"),
    Word("FLOCCINAUCINIHILIPILIFICATION"),
    Word("HIPPOPOTOMONSTROSESQUIPPEDALIOPHOBIA"),
    Word("PSEUDOPSEUDOHYPOPARATHYROIDISM"),
    Word("ELECTROENCEPHALOGRAPHICALLY"),
    Word("SPECTROPHOTOFLUOROMETRICALLY"),
    Word("THYROPARATHYROIDECTOMIZED"),
    Word("INCOMPREHENSIBILITIES"),
    Word("PSYCHOPHYSICOTHERAPEUTICS"),
    Word("UNCHARACTERISTICALLY"),
    Word("IMMUNOELECTROPHORESIS"),
    Word("COUNTERREVOLUTIONARIES"),
    Word("INTERDISCIPLINARILY")
]

setWords = []

def findIndices(word: str, letter: str):
  return [i for i in range(len(wordsToSet)) if word[i] == letter]

crosswordWidth = 50
crosswordHeight = 50

def validateCrossword(words, width, height):
  valid = True
  for x in range(width):
    for y in range(height):
      chars = [word.GridGet(x, y) for word in words if word.GridGet(x, y) != "_"]
      if len(chars) > 1:
        for char in chars:
          if char != chars[0]:
            valid = False
            break
  return valid

for _ in range(2):
  if len(setWords) == 0:
    currentWord = wordsToSet.pop()
    currentWord.SetVertical(random.randint(0, 1) == 1)
    currentWord.SetPosition(random.randint(0, crosswordWidth - currentWord.GetWidth()), random.randint(0, crosswordHeight - currentWord.GetHeight()))
    setWords.append(currentWord)
  else:
    currentWord = wordsToSet.pop()
    currentWord.SetVertical(random.randint(0, 1) == 1)
    stopLoop = False
    for x in range(crosswordWidth):
      for y in range(crosswordHeight):
        if validateCrossword(setWords + [currentWord], crosswordWidth, crosswordHeight):
          currentWord.SetPosition(x, y)
          setWords.append(currentWord)
          stopLoop = True
          break
      if stopLoop:
        break

    
  
for y in range(crosswordHeight):
  print(reduce(lambda x, y: x + y, [([word.GridGet(x, y) for word in setWords])[0] for x in range(crosswordWidth)]))

# def genCrossword(width, height):
#   crossword = [[" " for _ in range(width)] for _ in range(height)]

