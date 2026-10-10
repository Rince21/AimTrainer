import numpy as np
import cv2 as cv
from threading import Thread

def Main():
    image = cv.imread('assets/mockCam.png')
    cv.imshow('frame',image)
    cv.waitKey(1000)
    gray = cv.cvtColor(image,cv.COLOR_BGR2GRAY)
    (minVal,maxVal,minLoc,maxLoc)=cv.minMaxLoc(gray)
    print (minVal,maxVal,minLoc,maxLoc)
    cv.circle(gray, maxLoc, 5, (255, 0, 0), 2)
    cv.imshow('frame',gray)
    cv.waitKey(2000)

class BildErkennung:
    def __init__(self,_main):
        self._main = _main
        self._main.bildErkennungThread = Thread(target=self.Update, args=()).start()
        return

    def Update(self):
        while True:
            if self._main.camFrameNew ==True:
                self._main.camFrameNew = False
                #print(self._main.colorArray)
                self.res = LaserErkennungMinMax(self._main.camFrameCropped, self._main.colorThresh)
                self._main.maskFrame = self.res[1]
                if self.res[0]:
                    self._main.coords = self.res[0]
                    self._main.coordsNew = True
            else:
                cv.waitKey(1)

def LaserErkennungMinMax(frame,thresh):
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    (minVal, maxVal, minLoc, maxLoc) = cv.minMaxLoc(gray)
    #print (maxVal)
    if maxVal > thresh:
        cv.circle(gray, maxLoc, 5, (255, 0, 0), 2)
        return maxLoc,gray
    else:
        return None, gray

def MethodMoments(frame):
    contours, hierarchy = cv.findContours(frame, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    if contours:
        maxcon = contours[0]
        for cont in contours:
            if len(cont)> len(maxcon):
                maxcon = cont
        #print(maxcon)
        if len(maxcon) ==1:
            #print ("len 1")
            return (maxcon[0,0,0],maxcon[0,0,1])
        M = cv.moments(maxcon)
        #print ("m:",M)
        if M['m00'] != 0:
            x = 1 / M['m00']
        # x = round(M['m10']/M['m00'])
        # y = round(M['m01']/M['m00'])
        # print (x,y)
            #print ("Mcoords:",round(M['m10'] * x), round(M['m01'] * x))
            return (round(M['m10'] * x), round(M['m01'] * x))
    return None
    #if len(contours) > 1:
    #    #print ("cont:")
    #    for cont in contours:
    #        #print (len(cont),cont)
    #        if len(cont)>1:
    #            try:
    #                M = cv.moments(contours[0])
    #                x = 1 / M['m00']
    #                # x = round(M['m10']/M['m00'])
    #                # y = round(M['m01']/M['m00'])
    #                # print (x,y)
    #                return (round(M['m10'] * x), round(M['m01'] * x))
    #            except:
    #                return None
    #else:


def MethodCircles(frame):
    circles = cv.HoughCircles(frame,cv.HOUGH_GRADIENT,1,20,param1=50,param2=30,minRadius=1,maxRadius=3)
    if circles:
        print (circles)
    return

def MethodFrameSum(frame):
    leftmost = 0
    rightmost = 0
    topmost = 0
    bottommost = 0
    temp = 0
    for i in range(len(frame)):
        if np.sum(frame[i]) != 0.0:
            rightmost = i
            if temp == 0:
                leftmost = i
                temp = 1
    for i in range(len(frame[0])):
        if np.sum(frame[:,i]) != 0.0:
            bottommost = i
            if temp == 1:
                topmost = i
                temp = 2

    laserx = int(np.round((rightmost + leftmost) / 2))
    lasery = int(np.round((bottommost + topmost) / 2))
    #print (laserx,lasery)
    if laserx + lasery <4:
        return None
    return laserx, lasery

def MethodFrameSumSearch(frame):
    column = -1
    row = -1
    i = 0
    while column == -1 and i < len(frame):
        if np.sum(frame[i]) != 0.0:
            column = i
        else:
            i +=3
    if column >-1:
        i = 0
        while row ==-1 and i < len(frame[0]):
            if frame[column,i] != 0.0:
                row = i
            else:
                i+=1
    if row > -1:
        #print (column,row)
        return column, row
    else:
        return None

if __name__== "__main__":
    Main()

#def MethonMinMax(frame):


