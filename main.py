import cv2
import numpy as np
import time
import os
import HandTrackingModule as htm

folderPath = "header"
myList = os.listdir(folderPath)
print(myList)
overlayList = []
drawColor = (255, 0, 255)
brushThinkcness = 15

for imPath in myList:
    image = cv2.imread(f'{folderPath}/{imPath}') #read image path for every image in the list
    overlayList.append(image) #store the image that was read

print(len(overlayList))

header = overlayList[0] #set header to first image of the list
eraserThickness = 50

cap = cv2.VideoCapture(0)
cap.set(3,1998)
cap.set(4, 820)

imgCanvas = np.zeros((720, 1280, 3), np.uint8)

detector = htm.handDetector(detectionConfidence= 0.85)
xp, yp = 0, 0

while True:
    success, img = cap.read()
    header = cv2.resize(header, (1280, 120))

    # IMPORT IMAGE
    img = cv2.flip(img, 1)


    # FIND HANDLANDMARK
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=False) #contain position of every landmark

    if len(lmList) != 0:
        #print(lmList)

        x1, y1 = lmList[8][1:] #take index finder tip (take value from 1 to the end, so x and y not the id)
        x2, y2 = lmList[12][1:] # take one for middle finger


        

    
        # CHECK WHICH FINGERS ARE UP (INDEX FINGER = DRAW)
        fingers = detector.fingersUp()
        #print(fingers)


        # IF selection mode - two fingers are up

        if fingers[1] and fingers [2]:
            xp, yp = 0, 0

            print("Selection Mode")
            #Checking color click
            if y1 < 125:
                if 250 < x1 < 450:
                    header = overlayList[0]
                    drawColor = (255, 0, 255)
                elif 450 <= x1 < 750:
                    header = overlayList[1]
                    drawColor = (200, 0, 0)
                elif 800 < x1 < 950:
                    header = overlayList[2]
                    drawColor = (0, 200, 0)
                elif 950  < x1 < 1200:
                    header = overlayList[3]
                    drawColor = (0, 0, 0)

            cv2.rectangle(img, (x1, y1-25), (x2, y2 + 25), drawColor, cv2.FILLED)

        

        # If drawing mode - index finger is up
        elif fingers[1] and fingers[2] == False:
            
            print("Drawing Mode")
            

            if xp == 0 and yp == 0:
                xp =x1
                yp = y1

            

            if drawColor == (0, 0, 0):

                gray = cv2.cvtColor(imgCanvas, cv2.COLOR_BGR2GRAY) #convert to gray scale to convert into binary
                _, binary = cv2.threshold(gray, 2, 25, cv2.THRESH_BINARY) #convert to binary for the function

                numLabels, labels, stats, centroids = cv2.connectedComponentsWithStats(binary)

                componentID = labels[y1, x1] #identify what component they are at that position

                #delete the entire component
                if componentID != 0:
                    imgCanvas[labels == componentID] = (0, 0, 0)



            else:
                cv2.line(img, (xp, yp), (x1, y1), drawColor, brushThinkcness)
                cv2.line(imgCanvas, (xp, yp), (x1, y1), drawColor, brushThinkcness)

            xp,yp = x1, y1

        else:
            xp, yp = 0, 0
            

        header = cv2.resize(header, (1280, 120))
        
#emerging canvas into live capture img
    imgGray = cv2.cvtColor(imgCanvas, cv2.COLOR_BGR2GRAY)
    _, imgInv = cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
    imgInv = cv2.cvtColor(imgInv, cv2.COLOR_GRAY2BGR)

    img = cv2.bitwise_and(img, imgInv)
    img = cv2.bitwise_or(img, imgCanvas)

    img[0:120, 0:1280] = header #define the height and width of the img that will be showing the header

    #img = cv2.addWeighted(img, 0.5, imgCanvas, 0.5, 0) #blend the two images together

    cv2.imshow("image", img)
    cv2.waitKey(1)

