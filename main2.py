from time import perf_counter
#import sys
#print (sys.version)
#print (help('modules'))

import bilderkennung
import numpy as np
import camInput
import playVideo
import GUImanager
import cv2 as cv
import time
import trapezoidMapping
import json

class Main:
    def __init__(self):
        global config

        with open("config.json") as json_data_file:
            config = json.load(json_data_file)

    def Tick(self):
        global processTime
        time = perf_counter()
        diff = time - processTime
        processTime = time
        return diff


    def InitializeComponents(self,szene,config,playback=False,record=False):
        global videoStream
        global guiManager

        if playback:
            videoStream = playVideo.WebcamVideoStream(szene).start()
        else:
            videoStream = camInput.WebcamVideoStream(record=record,szene=szene).start()

        guiManager = GUImanager.GUImanager(config)
        #if szene == 'cam':
        #    guiManager = GUImanager.GUIManagerCamCalib(config)
        #if szene == 'color':
        #    guiManager = GUImanager.GUIManagerColorCalib(config)
        #if szene == 'game':
        #    guiManager = GUImanager.GUIManagerGame(config,gameType=gameType)

        global processTime
        processTime = perf_counter()


def UpdateLoop(szene):
    global frame
    global mask1
    global _array
    global countOfHits
    tick = Tick()
    #if False:
    if videoStream.new:
        if szene == 'cam':
            frame = videoStream.read()
            videoStream.new = False
            if videoStream.recordBoole:
                videoStream.out.write(frame)
            guiManager.UpdateGUI(tick,frame, None,cropCoords)
        elif szene == 'color':
            frame = videoStream.read()
            videoStream.new = False
            links = int(np.floor(cropCoords[3] * 0.05 + cropCoords[2] * 0.95))
            rechts = int(np.floor(cropCoords[3] * 0.45 + cropCoords[2] * 0.45))
            oben = int(np.floor(cropCoords[1] * 0.1 + cropCoords[0] * 0.9))
            unten = int(np.floor(cropCoords[1] * 0.45 + cropCoords[0] * 0.45))

            coords, mask1 = bilderkennung.LaserErkennung(frame[links:rechts, oben:unten], _array)
            if coords:
                countOfHits += 1
            if coords and szene == 'game':
                guiManager.objHandler.CheckForHit()
                # guiManager.objHandler.CheckForHit(coords[0], coords[1])
            guiManager.UpdateGUI(tick, frame, mask1, cropCoords)
        

        else:
            frame = videoStream.read()
            videoStream.new = False
            coords, mask1 = bilderkennung.LaserErkennung(frame[cropCoords[2]:cropCoords[3],cropCoords[0]:cropCoords[1]], _array)
            if coords:
                countOfHits += 1
            if coords and szene == 'game':
                #guiManager.objHandler.CheckForHit()
                print (coords)
                newCoords=trapezoidMapping.TrapezToQuad([coords[0] + cropCoords[0], coords[1] + cropCoords[2]], camCalibPoints)
                print (newCoords)
                newCoords=trapezoidMapping.QuadToRect(newCoords,beamerResolution)
                print(newCoords)
                newCoords=[newCoords[0]+laserCorrection[0],newCoords[1]+laserCorrection[1]]
                guiManager.objHandler.CheckForHit(newCoords[0], newCoords[1])
                guiManager.objHandler.ClearPositionHistories()
            guiManager.UpdateGUI(tick, frame, mask1,cropCoords)
    else:
        guiManager.UpdateGUI(tick,None,None,cropCoords)
    if szene == 'color' or szene == 'color2':
        _array = np.array([[guiManager.hmin.get(),guiManager.smin.get(),guiManager.vmin.get()],[guiManager.hmax.get(),guiManager.smax.get(),guiManager.vmax.get()]])
    return tick


def LoadConfig():
    global cropCoords
    global colorArray

    camCalibPoints = [config["calibration"]["linksunten"], config["calibration"]["rechtsunten"],
                      config["calibration"]["rechtsoben"], config["calibration"]["linksoben"]]
    links = min(camCalibPoints[0][0], camCalibPoints[3][0])
    rechts = max(camCalibPoints[1][0], camCalibPoints[2][0])
    oben = min(camCalibPoints[2][1], camCalibPoints[3][1])
    unten = max(camCalibPoints[0][1], camCalibPoints[1][1])
    cropCoords = np.array([links, rechts, oben, unten])
    camResolution = config["hardware"]["camResolution"]
    beamerResolution = config["hardware"]["beamerResolution"]
    laserCorrection = config["calibration"]["laserCorrection"]
    colorArray = np.array(config["calibration"]["colorArray"])


guiManager = None



camCalibPoints=[config["calibration"]["linksunten"],config["calibration"]["rechtsunten"],config["calibration"]["rechtsoben"],config["calibration"]["linksoben"]]
print (camCalibPoints)
links= min(camCalibPoints[0][0],camCalibPoints[3][0])
rechts= max(camCalibPoints[1][0],camCalibPoints[2][0])
oben = min(camCalibPoints[2][1],camCalibPoints[3][1])
unten = max(camCalibPoints[0][1],camCalibPoints[1][1])
cropCoords = np.array([links,rechts,oben,unten])
print (cropCoords)
camResolution = config["hardware"]["camResolution"]
beamerResolution= config["hardware"]["beamerResolution"]
laserCorrection=config["calibration"]["laserCorrection"]
#_startArray =  np.array([[0,0,220],[360, 255, 255]])
_startArray =  np.array(config["calibration"]["colorArray"])

_array = _startArray


#szene = 'cam'
#szene = 'color'
szene = 'game'
gameType = 'mozambique'
#gameType = 'bounce'
#gameType = 'duck'
#gameType = 'draw'

import sys
if sys.platform == "linux" or sys.platform == "linux2":
    InitializeComponents(szene,config=config,playback=False)
else:
    InitializeComponents(szene, config=config, playback=True)

i=0
ticksum = 0
countOfHits = 0
while videoStream.grabbed:# and ticksum < 240:
#while videoStream.grabbed and ticksum < 240:

#while True:
    i +=1
    ticksum += UpdateLoop(szene)
    if sys.platform == "linux" or sys.platform == "linux2":
        cv.waitKey(1)
    else:
        cv.waitKey(400)

    #print (i)
print ("FPS: ",600/ticksum)
print ("HitsScanned: ", countOfHits)
if videoStream.recordBoole:
    videoStream.out.release()
videoStream.stop()
videoStream.closeConnection()
# Drei Funktionen hier: Start CamCalib, StartColorCalib, StartGame