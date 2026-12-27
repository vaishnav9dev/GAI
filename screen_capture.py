import mss 
import mss.tools

#create a screenshot object
#This opens the screen capture
#with statement automatically handles the cleanup 
#when we finish using it
with mss.mss() as screenshot:

    #MSS provides information about 
    # available monitors
    #monitors[0] represents the combined virtual desktop
    #monitors[1] represents the first monitor
    #monitors[2] represents the second monitor,if available
    monitor=screenshot.monitors[1]

    #Captures the screen
    image=screenshot.grab(monitor)

    mss.tools.to_png(image.rgb,image.size,output="screenshot.png")
    print("Screenshot saved succesfully")

    print("Screenshot caputred")
    print("Width:",image.width)
    print("Height:",image.height)

#PIXEL smallest individual picture elemenet in a digital image
#A screen shot with resolution 1920 * 1080 contains
#                               1920*1080=2,073,600 individual pixels
#EAch pixel contains colourful information
