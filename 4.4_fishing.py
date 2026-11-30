app.background = gradient('lightSkyBlue', 'orange', start='top')
Circle(250, 335, 50, fill='gold')
Rect(0, 300, 400, 100, fill='dodgerBlue')
Polygon(0, 270, 0, 350, 50, 350, 85, 315, 100, 270, fill='sienna')
Line(0, 240, 140, 160)
fishingLine = Line(140, 160, 140, 340, lineWidth=1)
fishBody = Oval(340, 340, 50, 30, fill='salmon')
fishTail = Polygon(350, 340, 380, 350, 380, 330, fill='salmon')
def pullUpFish():
    fishingLine.x2 = 140
    fishingLine.y2 = 225
    fishBody.rotateAngle = 90
    fishBody.centerX = 140
    fishBody.centerY = 250
    fishTail.rotateAngle = 90
    fishTail.centerX = 140
    fishTail.top = 255
def onKeyPress(key):
    if (key == 'r'):
        fishingLine.x2 = 140
        fishingLine.y2 = 340
        fishBody.rotateAngle = 0
        fishBody.centerX = 340
        fishBody.centerY = 340
        fishTail.rotateAngle = 0
        fishTail.centerX = 365
        fishTail.centerY = 340
def onMouseDrag(mouseX, mouseY):
    
    if mouseY < 320:
        fishingLine.x2=mouseX
        fishingLine.y2=320
        return
    fishingLine.x2=mouseX
    fishingLine.y2=mouseY
    if (fishBody.left < 140):
        pullUpFish()
        return
    
    if (mouseX > fishBody.centerX):
        
        return
    if (abs(mouseX - fishBody.centerX) > 80):
        
        return
    
    fishBody.centerX = mouseX + 25
    fishBody.centerY = mouseY
    fishTail.centerX = mouseX + 50
    fishTail.centerY = mouseY
    
    if (fishBody.left < 140):
        pullUpFish()
        return

