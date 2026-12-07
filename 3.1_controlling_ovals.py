app.background = gradient('skyBlue', 'lightBlue', start='top')

o = Oval(200, 200, 200, 200, fill=gradient('lemonChiffon', 'gold'))

def onMouseMove(mouseX, mouseY):
    newWidth = mouseX
    newHeight = mouseY
    if (newWidth == 0):
        newWidth = 1
    if (newHeight == 0):
        newHeight = 1
    o.width = newWidth
    o.height = newHeight
    pass
