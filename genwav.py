import soundfile as sf
from math import sin, pi

class SinOsc:
  def __init__(self, freq, sr):
    self.freq = freq
    self.sr = sr
    self.phase = 0
  def SetFreq(self, freq):
    self.freq = freq
  def Process(self):
    self.phase += self.freq / self.sr
    return sin(self.phase*2*pi)

# generate a 440Hz sine wave
modInterval = 1.0
modAmount = 10.0
baseFreq = 110
modulator = SinOsc(modInterval, 44100)
carrier = SinOsc(baseFreq, 44100)
def genSample(time):
  modulator.SetFreq(modInterval * baseFreq)
  carrier.SetFreq(baseFreq + modAmount * (1-time) * baseFreq * modulator.Process())
  return carrier.Process()

sf.write("test.wav", [genSample(i/44100) for i in range(0, 44100)], 44100)
print("Done")
