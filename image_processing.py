import cv2

image=cv2.imread("screenshot.png")

if image is None:
    print("IMage could not be loaded")

else:
    print("Image loaded succesfully")

    print("Image dimension:",image.shape)

    cv2.imshow("GAI Screenshot",image)

    #Conversion to gray
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

    print("Original Shape:",image.shape)
    print("GrayScale shape:",gray.shape)

    #(width,height)
    resized=cv2.resize(image,(800,600))
    cv2.imshow("Resized Image",resized)

    #Image cropping
    #Selecting a particular region portion of a image

    #image[y1:y2, x1:x2]
    #y1,y2 start and end vertical coordinate
    #x1,x2 start and end horizantal coordinate
    cropped=image[100::700,500:1100]

    cv2.imshow("Cropped Image",cropped)

    #threshold
    #Thresholding is an image processing technique used to seperate pixels based on their on their intensity
    #Imagine we ahve a grayscale image
    #Some pixels are dark,while others are bright
    #Threshold 150 pixels above 150 becomes white(255) and below 150 become black (0)

    _,threshold=cv2.threshold(gray,150,255,cv2.THRESH_BINARY)

    cv2.imshow("Threshold image", threshold)

    #Edge detection is a boundary where image intensity or color changes signifcantly
    #Opencv provides an algorithm called Canny Edge Detection

    edges=cv2.Canny(gray,100,200)

    cv2.imshow("Detected Edges",edges)

    #Contour detection 
    #It is a curve joining points along the boundary of an object

    contours,hierarchy=cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    contour_image = image.copy()

    cv2.drawContours(
        contour_image,
        contours,
        -1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Contours", contour_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    cv2.imshow("Original Image",image)

    cv2.imshow("Grayscale Image",gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
