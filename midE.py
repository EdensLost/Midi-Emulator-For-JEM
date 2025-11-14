#midE.py

"""
      This is the main file for the midE emulator and it is really simple to use!
      
       This can only be used in Jython Music as it was built in it unfortunately.
      
            All that is needed to do to create it is call something like:
   
                       --------------------------------------
                       {             m = MidiIn()           }
                       --------------------------------------
                                         
     This is exactly the same way you create a normal midi for easy functionality
         but there is also a hidden parameter you can use if it is too small
         
                       ----------------------------------------
                       {           m = MidiIn(scale)          }
                       ----------------------------------------
     
                     
            The {scale} parameter is optional and set at a default of (1.0) 
                    but can be as large or as small as you'd like
   
   
                                !!! ATTENTION !!!
   
      !!!!!!!!!    One small thing is you should try to only   !!!!!!!!!
      !!!!!!!!!  use interger numbers if you are interested in !!!!!!!!! 
      !!!!!!!!!   testing your code with the joystick because  !!!!!!!!!
      !!!!!!!!!    the values will be wrong but if you aren't  !!!!!!!!!
      !!!!!!!!!        using the joystick then incriments      !!!!!!!!!
      !!!!!!!!!        of 0.5 are recommended for keeping      !!!!!!!!!
      !!!!!!!!!                correct key spacings            !!!!!!!!!
   
   
      The functions you have access to are practically identical to what the midi
      library uses and as such all you should need to do when connecting to a real
      midi keyboard is change:
   
         ---------------------------------------------------------------
         {   m = MidiIn(scale) ---------- TO -----------> m = MidiIn()   }
         ---------------------------------------------------------------
   
            If you do that everything should work as you've already 
                         written for your midi program!
                         
                                    Good luck!
"""




###################
##### Imports #####
###################

from gui import *
from music import mapValue


""" 
If you are using the midi and interested 
   in how it works scroll until the 
     next three quotaion comment 
"""
###############################
##### Extra gui functions #####
###############################


##### Scaled & Centered Objects #####

##### Icons #####
# Creates a scaled icon
def scaledIcon (fileName, scale):
   img = Icon(fileName)

   # Sets the size
   width = int(img.getWidth() * scale)
   height = int(img.getHeight() * scale)
   
   # Updates the background size and returns it
   return Icon(fileName, width, height)



# Adds an image centered at a point
def addCenteredIcon (window, icon, x, y):
   newX = x - (icon.getWidth() / 2)
   newY = y - (icon.getHeight() / 2)

   window.add(icon, newX, newY)
   


##### Basic Objects #####

# Creates a scaled and centered rectangle
def centerRect (x, y, width, height, color = Color.BLACK, filled = False, outline = 3):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return Rectangle(x1, y1, x2, y2, color, filled, outline)

# Creates a scaled label
def scaledLabel (text, centering, size = 12, color = Color.BLACK, style = Font.BOLD, name = "Dialog"):
   labelS = Label(text, centering, color)
   labelS.setFont(Font(name, style, size))
   
   return labelS



##### Music Controls #####

# XYPad(x1, y1, x2, y2, updateFunction, foreground, background, outline, outlineThickness, trackerRadius, crosshairsThickness)
# Creates a scaled and centered rotary
def centerXYPad (x, y, width, height, updateFunction, foreground, background, trackerRadius = 20):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return XYPad(x1, y1, x2, y2, updateFunction, foreground, background, foreground, 2, trackerRadius, 2)


# Creates a scaled and centered rotary
def centerRotary (x, y, width, height, minValue, maxValue, startValue, updateFunction, foreground, background):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return Rotary(x1, y1, x2, y2, minValue, maxValue, startValue, updateFunction, foreground, background, background)

# Creates a scaled and centered horizontal fader
def centerHFader (x, y, width, height, minValue, maxValue, startValue, updateFunction, foreground, background):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return HFader(x1, y1, x2, y2, minValue, maxValue, startValue, updateFunction, foreground, background, foreground)

# Creates a scaled and centered vertical fader
def centerVFader (x, y, width, height, minValue, maxValue, startValue, updateFunction, foreground, background):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return VFader(x1, y1, x2, y2, minValue, maxValue, startValue, updateFunction, foreground, background, foreground)



# Creates a scaled and centered button
def centerButton (x, y, width, height, updateFunction, foreground, background):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return Push(x1, y1, x2, y2, updateFunction, foreground, background, foreground)



# Creates a scaled and centered toggle
def centerToggle (x, y, width, height, startState, updateFunction, foreground, background):
   x1 = x - (width / 2)
   y1 = y - (height / 2)
   x2 = x + (width / 2)
   y2 = y + (height / 2)

   return Toggle(x1, y1, x2, y2, startState, updateFunction, foreground, background, foreground)



##### Complex Grouping Objects #####

# Creates a grid of rotaries based on rows and columns with its starting point in the center of the first rotary
def rotaryGrid (gridRows, gridColumns, startX, startY, width, height, separatorWidth, functions, minValue = 0, maxValue = 100, startValue = 0, foreColor = Color.WHITE, backColor = Color.BLACK):
   rotaryList = []
   
   for i in range(gridRows * gridColumns):
      rowNum = i % gridColumns
      colNum = i / gridColumns
      
      newRotary = centerRotary(startX + separatorWidth * rowNum, startY + separatorWidth * colNum, width, height, minValue, maxValue, startValue, functions[i], foreColor, backColor)
      rotaryList.append(newRotary)
      
   return rotaryList


# Creates a grid of toggles based on rows and columns with its starting point in the center of the first toggle
def toggleGrid (gridRows, gridColumns, startX, startY, width, height, separatorWidth, functions, startState = False, foreColor = Color.RED, backColor = Color.BLACK):
   toggleList = []
   
   for i in range(gridRows * gridColumns):
      rowNum = i % gridColumns
      colNum = i / gridColumns
      
      newToggle = centerToggle(startX + separatorWidth * rowNum, startY + separatorWidth * colNum, width, height, startState, functions[i], foreColor, backColor)
      toggleList.append(newToggle)
      
   return toggleList


# Creates a grid of buttons based on rows and columns with its starting point in the center of the first button
def buttonGrid (gridRows, gridColumns, startX, startY, width, height, separatorWidth, functions, foreColor = Color.RED, backColor = Color.BLACK):
   buttonList = []
   
   for i in range(gridRows * gridColumns):
      rowNum = i % gridColumns
      colNum = i / gridColumns
      
      newButton = centerButton(startX + separatorWidth * rowNum, startY + separatorWidth * colNum, width, height, functions[i], foreColor, backColor)
      buttonList.append(newButton)
      
   return buttonList



""" 
Here is where the midi actually starts 
"""

##########################
##### Midi constants #####
##########################

# Event names and their values
ALL_EVENTS = -1
NOTE_ON    = 144   
NOTE_OFF   = 128   
SET_INSTRUMENT = 192   




######################
##### Main Class #####
######################

def MidiIn(scale = 1.0):
   midi = MidE(scale)
   midi.generate()
   return midi

class MidE:
   # Creates the class and some of its base information
   def __init__(self, scale):
      self.scale = scale
      self.volume = 85
      self.channel = 0
      self.octave = 5
      self.printing = True
      self.checkEvent = 0
      
   # Runs the function you provide midiIn with
   def runFunction(self, event, channel, data1, data2):
      if (self.checkEvent == event or self.checkEvent == -1):
         if (self.printing):
            print"MPK mini 3 (MidiIn) - Event Type:", event, ", Channel:", channel, ", Data 1:", data1, ", Data 2:", data2
         
         self.function(event, channel, data1, data2)
      
   # Allows for an event to cause the function you give it to be runnable
   def onInput(self, eventType, function):
      self.function = function
      self.checkEvent = eventType
      
   # Allows for the NOTE_ON event to cause a function to be runnable
   def onNoteOn(function):
      onInput(NOTE_ON, function)
      
   # Allows for the NOTE_OFF event to cause a function to be runnable
   def onNoteOff(function):
      onInput(NOTE_OFF, function)
      
   # Allows for the SET_INSTRUMENT event to cause a function to be runnable
   def onSetInstrument(function):
      onInput(SET_INSTRUMENT, function)
      
   # Turns on printing for midi output
   def showMessages(self):
      self.printing = True
      
   # Turns off printing for midi output
   def hideMessages(self):
      self.printing = False

   # Generates the midi keyboard display
   def generate(self):
      ###################
      ##### Display #####
      ###################
      
      # Sets the display scale
      displayScale = self.scale
      
      # Creates a function that lets parameters be scaled to the window size instead of based on pixels
      def toWindowScale(num):
         return int(num * displayScale)
      
      # Gets the image for the background
      bg = scaledIcon("Midi Keyboard.png", displayScale)
      
      # Sets the size of display
      windowWidth = bg.getWidth() 
      windowHeight = bg.getHeight() 
      
      # Prints out the dimensions of the window
      #print("\nWidth: " + str(windowWidth) + "\nHeight: " + str(windowHeight))
      
      # Creates the display tp fit the background size
      window = Display("Midi Emulator", windowWidth, windowHeight, (1920 / 2) - (windowWidth / 2), (1080 / 2) - (windowHeight / 2), Color(0, 0, 0))
      
      # Adds the background to the display
      window.add(bg, 0, 0)
      
      
      #########################
      ##### Volume Slider #####
      #########################
      faderVolLabel = scaledLabel("Vol: ...    ", CENTER, toWindowScale(14), Color.BLACK)
      window.add(faderVolLabel, toWindowScale(534), toWindowScale(18))
      faderVolLabel.setText("Vol: " + str(self.volume))  
   
      
      def updateVoulme(vol):
         self.volume = vol
         faderVolLabel.setText("Vol: " + str(vol))
         
      
      volumeFader = centerHFader(toWindowScale(564), toWindowScale(42), toWindowScale(132), toWindowScale(15), 0, 127, self.volume, updateVoulme, Color.RED, Color.BLACK)
      window.add(volumeFader)   
      
      
      ###############################
      ##### Drumpad Toggle Grid #####
      ###############################
      
      ##### Drumpad functions #####
      
      #"""
      
      def drumEvent(state, padNum):
         eventState = 0
         eventVol = -1
         if (state):
            eventState = NOTE_ON
            eventVol = self.volume
         else:
            eventState = NOTE_OFF
            eventVol = 0
            
         self.runFunction(eventState, 9, padNum, eventVol)   

      def drumpad40 (state): drumEvent(state, 40)
      def drumpad41 (state): drumEvent(state, 41)
      def drumpad42 (state): drumEvent(state, 42)
      def drumpad43 (state): drumEvent(state, 43)
      def drumpad36 (state): drumEvent(state, 36)
      def drumpad37 (state): drumEvent(state, 37)
      def drumpad38 (state): drumEvent(state, 38)
      def drumpad39 (state): drumEvent(state, 39)
        
         
      
      ##### Drumpad grid info #####
      drumpadRows = 2         # The amount of rows the drumpad has
      drumpadColumns = 4      # The amount of columns the drumpad has
      
      drumpadStartX = toWindowScale(168)        # The x of the start point
      drumpadStartY = toWindowScale(55)         # The y of the start point
      
      drumpadButtonWidth = toWindowScale(54)       # The width of the buttons
      drumpadButtonHeight = toWindowScale(54)      # The height of the buttons
      
      drumpadButtonDistance = toWindowScale(68)    # The distance between each centerpoint of the buttons
      
      drumpadButtonsFuncts = [drumpad40, drumpad41, drumpad42, drumpad43, drumpad36, drumpad37, drumpad38, drumpad39]
      
      toggles = buttonGrid(drumpadRows, drumpadColumns, drumpadStartX, drumpadStartY, drumpadButtonWidth, drumpadButtonHeight, drumpadButtonDistance, drumpadButtonsFuncts)
      
      for item in toggles:
         window.add(item)
      #"""
         
      
      
      
      #####################
      ##### Dial Grid #####
      #####################
      
      ##### Dial functions #####
      
      def dialEvent(value, dialNum):
         self.runFunction(176, self.channel, dialNum, value)

      def dial70(value): dialEvent(value, 70)
      def dial71(value): dialEvent(value, 71)
      def dial72(value): dialEvent(value, 72)
      def dial73(value): dialEvent(value, 73)
      def dial74(value): dialEvent(value, 74)
      def dial75(value): dialEvent(value, 75)
      def dial76(value): dialEvent(value, 76)
      def dial77(value): dialEvent(value, 77)

      #dial = centerDial(toWindowScale(439), toWindowScale(87), toWindowScale(40), toWindowScale(40), 0, 127, 1, dial70, Color.WHITE, Color.BLACK)
      #window.add(dial)

      
      #"""
      ##### Dial grid info #####
      dialRows = 2         # The amount of rows the dials have
      dialColumns = 4      # The amount of columns the dials have
      
      dialStartX = toWindowScale(439)        # The x of the start point
      dialStartY = toWindowScale(85)         # The y of the start point
      
      dialRotaryWidth = toWindowScale(40)       # The width of the dials
      dialRotaryHeight = toWindowScale(40)      # The height of the dials
      
      dialRotaryDistance = toWindowScale(58)    # The distance between each centerpoint of the dials
      
      dialRotariesFuncts = [dial70, dial71, dial72, dial73, dial74, dial75, dial76, dial77]
      
      dials = rotaryGrid(dialRows, dialColumns, dialStartX, dialStartY, dialRotaryWidth, dialRotaryHeight, dialRotaryDistance, dialRotariesFuncts)
      
      for item in dials:
         window.add(item)
      #"""
   
      
      ##########################
      ##### Octave Buttons #####
      ##########################
      curOctaveBacking = centerRect(toWindowScale(450), toWindowScale(42), toWindowScale(72), toWindowScale(29), Color.BLACK, True)   
      window.add(curOctaveBacking)
   
      curOctaveLabel = scaledLabel("Octave: 127", CENTER, toWindowScale(14), Color.WHITE)
      window.add(curOctaveLabel, toWindowScale(410), toWindowScale(32))   
      curOctaveLabel.setText("Octave: " + str(self.octave - 1))  
   
      def upOctave(state):
         if self.octave < 9 and state:
            self.octave += 1
            curOctaveLabel.setText("Octave: " + str(self.octave - 1))
         
      def downOctave(state):
         if self.octave > 1 and state:
            self.octave -= 1
            curOctaveLabel.setText("Octave: " + str(self.octave - 1))
      
      octaveButtons = buttonGrid(1, 2, toWindowScale(68), toWindowScale(116), toWindowScale(26), toWindowScale(15), toWindowScale(34), [downOctave, upOctave], Color.RED, Color.BLACK)

      for item in octaveButtons:
         window.add(item)
         
      upOctaveLabel = scaledLabel("Oct /\\", CENTER, toWindowScale(9), Color.WHITE)
      window.add(upOctaveLabel, toWindowScale(90), toWindowScale(110))
      
      downOctaveLabel = scaledLabel("Oct \\/", CENTER, toWindowScale(9), Color.WHITE)
      window.add(downOctaveLabel, toWindowScale(57), toWindowScale(110))
      
      
      
      ####################
      ##### Keyboard #####
      ####################
      
      ##### Keyboard functions #####
      # Creates an octive of accidental keys
      def accidentalOctive(x, y, width, height, functions):
         ## First accidental part
         firstStartX = toWindowScale(x)      # The x of the start point
         secondStartX = toWindowScale(x + 115)     # The x of the start point for the second set of accidentals
         startY = toWindowScale(y)      # The y of the start point
         
         buttonWidth = toWindowScale(width)       # The width of the buttons
         buttonHeight = toWindowScale(height)      # The height of the buttons
         
         firstButtonDistance = toWindowScale(44)    # The distance between each centerpoint of the toggles
         secondButtonDistance = toWindowScale(40)    # The distance between each centerpoint of the toggles
         
         accidentalKeys = buttonGrid(1, 2, firstStartX, startY, buttonWidth, buttonHeight, firstButtonDistance, functions[:2], Color.BLACK, Color.WHITE)
         accidentalKeys.extend(buttonGrid(1, 3, secondStartX, startY, buttonWidth, buttonHeight, secondButtonDistance, functions[2:], Color.BLACK, Color.WHITE))
      
         return accidentalKeys
      
      # Creates a key event that outputs a pitch based on the given offset
      def keyEvent(state, pitchOffset):
         eventState = 0
         eventVol = -1
         if (state):
            eventState = NOTE_ON
            eventVol = self.volume
         else:
            eventState = NOTE_OFF
            eventVol = 0
            
         self.runFunction(eventState, self.channel, (self.octave * 12) + pitchOffset, eventVol)
         
      # All of the different keys you can press functions
      def keyC3(state): keyEvent(state, -12)
      def keyCS3(state): keyEvent(state, -11)
      def keyD3(state): keyEvent(state, -10)
      def keyDS3(state): keyEvent(state, -9)
      def keyE3(state): keyEvent(state, -8)
      def keyF3(state): keyEvent(state, -7)
      def keyFS3(state): keyEvent(state, -6)
      def keyG3(state): keyEvent(state, -5)
      def keyGS3(state): keyEvent(state, -4)
      def keyA3(state): keyEvent(state, -3)
      def keyAS3(state): keyEvent(state, -2)
      def keyB3(state): keyEvent(state, -1)
      def keyC4(state): keyEvent(state, 0)
      def keyCS4(state): keyEvent(state, 1)
      def keyD4(state): keyEvent(state, 2)
      def keyDS4(state): keyEvent(state, 3)
      def keyE4(state): keyEvent(state, 4)
      def keyF4(state): keyEvent(state, 5)
      def keyFS4(state): keyEvent(state, 6)
      def keyG4(state): keyEvent(state, 7)
      def keyGS4(state): keyEvent(state, 8)
      def keyA4(state): keyEvent(state, 9)
      def keyAS4(state): keyEvent(state, 10)
      def keyB4(state): keyEvent(state, 11)
      def keyC5(state): keyEvent(state, 12)
      
      ## Main keys
      keyboardMainStartX = toWindowScale(78)        # The x of the start point
      keyboardMainStartY = toWindowScale(268)         # The y of the start point
      
      keyboardMainButtonWidth = toWindowScale(36)       # The width of the toggles 34
      keyboardMainButtonHeight = toWindowScale(158)      # The height of the toggles
      
      keyboardMainButtonDistance = toWindowScale(38)    # The distance between each centerpoint of the toggles
   
      keyboardMainButtonFuncts = [keyC3, keyD3, keyE3, keyF3, keyG3, keyA3, keyB3, keyC4, keyD4, keyE4, keyF4, keyG4, keyA4, keyB4, keyC5]
     
      mainKeys = buttonGrid(1, 15, keyboardMainStartX, keyboardMainStartY, keyboardMainButtonWidth, keyboardMainButtonHeight, keyboardMainButtonDistance, keyboardMainButtonFuncts, Color.WHITE, Color.BLACK)
      
      for item in mainKeys:
         window.add(item)
         
      
      ## Accidental keys
      keyboardAccidentStart1X = 94       # The x of the start point
      keyboardAccidentStart2X = 360        # The x of the start point
      keyboardAccidentStartY = 238         # The y of the start point
      
      keyboardAccidentButtonWidth = 18      # The width of the buttons
      keyboardAccidentButtonHeight = 96      # The height of the buttons
      
      keyboardAccidentButtonFuncts1 = [keyCS3, keyDS3, keyFS3, keyGS3, keyAS3]
      keyboardAccidentButtonFuncts2 = [keyCS4, keyDS4, keyFS4, keyGS4, keyAS4]
      
      accidentalKeys = accidentalOctive(keyboardAccidentStart1X, keyboardAccidentStartY, keyboardAccidentButtonWidth, keyboardAccidentButtonHeight, keyboardAccidentButtonFuncts1)
      accidentalKeys.extend(accidentalOctive(keyboardAccidentStart2X, keyboardAccidentStartY, keyboardAccidentButtonWidth, keyboardAccidentButtonHeight, keyboardAccidentButtonFuncts2))
       
      
      for item in accidentalKeys:
         window.add(item)


      ##########################
      ##### Joystick Thing #####
      ##########################
      
      def joystickFunction(xVal, yVal):
         #print xVal, yVal   
      
         # Remaps values
         xVal = mapValue(xVal, 0, toWindowScale(50), 0, (128 * 128))
         yVal = mapValue(yVal, 0, toWindowScale(50), -127, 128)
         
         
         if (yVal > 0):
            yVal -= 1
            
         if (xVal > 64 * 128):
            xVal -= 1
         
         # Horizontal direction
         self.runFunction(224, self.channel, xVal % 128, xVal / 128)
         
         # Vertical direction
         self.runFunction(176, self.channel, 1, abs(yVal))
      
      joystickStartX = toWindowScale(84)        # The x of the start point
      joystickStartY = toWindowScale(46)         # The y of the start point
      
      joystickWidth = toWindowScale(50)       # The width of the xypad
      joystickHeight = toWindowScale(50)      # The height of the xypad
      
      joystickWidth = toWindowScale(50)       # The width of the xypad
      joystickHeight = toWindowScale(50)      # The height of the xypad
      
      joystickRadius = toWindowScale(15)      # The joystick size


      joystick = centerXYPad(joystickStartX, joystickStartY, joystickWidth, joystickHeight, joystickFunction, Color.WHITE, Color.BLACK, joystickRadius)
      
      def joystickReset(x = 0, y = 0):
         joystick.setPosition(toWindowScale(25), toWindowScale(25))
      
      joystick.onMouseUp(joystickReset)
      joystickReset()
      

      window.add(joystick)
      
      ###################
      ##### Credits #####
      ###################
      
      creditLable = scaledLabel("Made By: EdensLost", CENTER, toWindowScale(9), Color.WHITE)
      window.add(creditLable, toWindowScale(5), toWindowScale(355))
