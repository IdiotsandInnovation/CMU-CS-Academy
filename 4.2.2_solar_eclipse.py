app.background = 'powderBlue'
skyMask = Rect(0, 0, 400, 400, opacity=0)

sun = Circle(200, 200, 80, fill=gradient('yellow', 'gold'))
sunMask = Circle(200, 200, 80, fill='orangeRed', opacity=0)

moon = Circle(0, 200, 78, fill=gradient('grey', 'powderBlue', start='left'))
moonMask = Circle(0, 200, 78, opacity=0)

ground = Oval(200, 400, 1500, 1000, fill='darkGreen', align='top')

def moveMoon():
    moon.centerX += 20
    moonMask.centerX += 20
    if (moon.centerX > 400):
        moon.centerX = 0
        moonMask.centerX = 0
        skyMask.opacity = 0
        sunMask.opacity = 0
        moonMask.opacity = 0
        moon.rotateAngle = 0

def updateMasks():
    if (moon.centerX > sun.centerX):
        skyMask.opacity -= 10
        sunMask.opacity -= 10
        moonMask.opacity -= 10
        moon.rotateAngle = 180
    elif (moon.centerX > 0):
        skyMask.opacity += 10
        sunMask.opacity += 10
        moonMask.opacity += 10
        moon.rotateAngle = 0

def onKeyPress(key):
    if (key == 'space'):
        moveMoon()
        updateMasks()
    elif (key == 'up'):
        ground.centerY -= 5
    elif (key == 'down'):
        ground.centerY += 5

##### Place your code above this line, code below is for testing purposes #####
# test case:
onKeyPress('left')
onKeyPress('right')
onKeyPress('enter')
onKeyPress('a')
onKeyPress('l')
onKeyPress('3')
onKeyPress('?')

