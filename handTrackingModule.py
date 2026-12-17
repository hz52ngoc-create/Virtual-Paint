import cv2
import mediapipe as mp
import time


#create a class like in C++
class handDetector():
    def __init__(self, mode = False, maxHands = 2, detectionConfidence  =0.5, trackConfidence = 0.5):
        self.mode = mode
        self.maxHands = maxHands
        self.detectionConfidence = detectionConfidence
        self.trackConfidence = trackConfidence

        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands( 
            static_image_mode = self.mode, 
            max_num_hands = self.maxHands, 
            model_complexity = 1,
            min_detection_confidence = self.detectionConfidence, 
            min_tracking_confidence = self.trackConfidence)
        self.mpDraw = mp.solutions.drawing_utils


        self.tipIds = [4, 8, 12, 16, 20]

    def findHands(self, img, draw = True):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) #convert the read screen color to rgb format
        self.results = self.hands.process(imgRGB) #process detect hand in mediapipe format

        #print(results.multi_hand_landmarks)
        if self.results.multi_hand_landmarks:  # if hand is detected
            for handLms in self.results.multi_hand_landmarks: #for each hand detected in hand landmark
                if draw:
                    self.mpDraw.draw_landmarks(img, handLms, self.mpHands.HAND_CONNECTIONS) #draw dots & lines on a singular hand

        return img

    def findPosition(self, img, handNo = 0, draw = True):

        self.lmList = []


        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[handNo] #this would make program get first hand and landmark is a list

            for id, lm in enumerate(myHand.landmark):
                h, w, c = img.shape
                cx, cy = int (lm.x*w), int (lm.y*h)

                self.lmList.append([id, cx, cy])

                if draw:
                    cv2.circle(img, (cx, cy), 15, (0), cv2.FILLED)

        return self.lmList

    def fingersUp(self):

        fingers = []

        #Thumb
        if self.lmList[self.tipIds[0]][1] < self.lmList[self.tipIds[0] -1][1]: #checking whether tip on our thumb is right or left
            fingers.append(1)
        else:
            fingers.append(0)

        #4 fingers, check whether the tip of the four fingers are below the other landmark

        for id in range(1, 5):
            if self.lmList[self.tipIds[id]][2] < self.lmList[self.tipIds[id] -2][2]:
                fingers.append(1) # 1 is open and 0 is close
            else:
                fingers.append(0)

        return fingers

        
def main():
    pTime = 0
    cTime = 0
    cap = cv2.VideoCapture(0)

    detector = handDetector()


    while True:
        sucess, img = cap.read() #run webcam set up
        img = detector.findHands(img)
        lmList = detector.findPosition(img) 

        if len(lmList) != 0:
            print(lmList[8]) #this would only print values of 8th position



        cTime = time.time()
        fps = 1/(cTime - pTime)
        pTime = cTime


    
        cv2.putText(img, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_COMPLEX, 3, 255, 3)
    
    
    
        cv2.imshow("Camera", img)
        cv2.waitKey(1)
        


if __name__ == "__main__":
    main()
