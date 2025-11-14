from midE import *
from gui import *
from music import *

midiIn = MidiIn()

d = Display("miidi", 1000, 1000)

c = Circle(500, 500, 50)
d.add(c)

def printEvent(event, channel, data1, data2):
   if event == 224:
      location = mapValue(data2, 0, 127, 250, 750)
      c.setPosition(location, 500)


midiIn.onInput(ALL_EVENTS, printEvent)