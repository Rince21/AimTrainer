#!/usr/bin/python

import bilderkennung
import numpy as np
import camInput
import playVideo
import GUImanager
import cv2 as cv
from time import perf_counter
import trapezoidMapping
import json

gamedev = False

class Main:
    def __init__(self):

        self.LoadConfig()

        self.camFrame = None
        self.camFrameCropped = None
        self.camFrameNew = False
        self.maskFrame = None
        self.coords = None
        self.coordsNew = False
        self.sceneColor = False

        self.camThread = None
        self.bildErkennungThread=None


        import sys
        self.InitializeComponents(playback=gamedev)
        #if sys.platform == "linux" or sys.platform == "linux2":
        #    self.InitializeComponents(playback=False, record=False)
        #else:
        #    print ("startig playback")
        #    self.InitializeComponents(playback=True)


        self.framesum = 0
        self.lasersum = 0
        self.ticksum = 0
        self.coordsNew = False
        #try:
        #print ("loop started")
        while self.videoStream.grabbed:  # and ticksum < 240:
            # while videoStream.grabbed and ticksum < 240:
            # while True:
            #print ("video grabbed")
            self.framesum += 1
            self.UpdateLoop()
            #print ("sys.platform")
        #    if sys.platform == "linux" or sys.platform == "linux2":
            cv.waitKey(1)

        #    else:
        #        cv.waitKey(1)
        #except:
        #    try:
        #        self.camThread.stop()
        #        self.bildErkennungThread.stop()
        #    except:
        #        return

    def Tick(self):
        time = perf_counter()
        diff = time - self.processTime
        self.processTime = time
        return diff

    def InitializeComponents(self, playback=False, record=False):

        if playback:
            self.videoStream = playVideo.WebcamVideoStream(self,"cam")
        else:
            self.videoStream = camInput.WebcamVideoStream(self,record=False)

        self.bildErkennung = bilderkennung.BildErkennung(self)

        self.guiManager = GUImanager.GUIManager(self)
        self.processTime = perf_counter()
        print ("Components Initialized")



    def LoadConfig(self):
        with open("config.json") as json_data_file:
            self.config = json.load(json_data_file)

        self.camCalibPoints = [self.config["calibration"]["linksunten"], self.config["calibration"]["rechtsunten"],
                          self.config["calibration"]["rechtsoben"], self.config["calibration"]["linksoben"]]
        self.colorThresh = self.config["calibration"]["thresh"]
        self.cropLinks = self.config["calibration"]["cropLinks"]
        self.cropRechts = self.config["calibration"]["cropRechts"]
        self.cropOben = self.config["calibration"]["cropOben"]
        self.cropUnten = self.config["calibration"]["cropUnten"]

    def UpdateLoop(self):
        #print ("main update")
        #print (self.coordsNew)
        if self.coordsNew == True:
            if self.guiManager.scene=="game" or self.guiManager.scene=="lasertest":
                self.lasersum += 1
                self.coordsNew = False
                #print ("GameCoords FOund")
                self.trapezCoords = self.coords
                self.gameCoords = trapezoidMapping.TrapezToQuad([self.coords[0] + self.cropLinks, self.coords[1] + self.cropOben], self.camCalibPoints)
                self.quadCoords = [round(self.gameCoords[0],2),round(self.gameCoords[1],2)]
                self.gameCoords = trapezoidMapping.QuadToRect(self.gameCoords, self.config["hardware"]["beamerResolution"],self.config["calibration"]["areaReduction"])
                self.rectCoords = [round(self.gameCoords[0],0),round(self.gameCoords[1],0)]
                laserCorr = self.config["calibration"]["laserCorrection"]
                self.gameCoords = [self.gameCoords[0] + laserCorr[0], self.gameCoords[1] + laserCorr[1]]
                #print ("GameCoords found:" ,self.gameCoords,self.trapezCoords,self.quadCoords,self.rectCoords)
                self.guiManager.CheckCoords(self.gameCoords)

        self.tick= self.Tick()
        self.ticksum+=self.tick
        #print("Frames:",self.framesum,self.lasersum)
        #print ("FPS: ", self.framesum/self.ticksum,"LaserFPS:",self.lasersum/self.ticksum, "Runtime:",self.ticksum)
        self.guiManager.Update(self.tick)
        return self.tick



_main = Main()

#import sys
#if sys.platform == "linux" or sys.platform == "linux2":
#    _main.InitializeComponents(playback=False,record=False)
#else:
#    _main.InitializeComponents(playback=True)
#
#i=0
#ticksum = 0
#countOfHits = 0
#while videoStream.grabbed:# and ticksum < 240:
##while videoStream.grabbed and ticksum < 240:
#
##while True:
#    i +=1
#    ticksum += UpdateLoop(szene)
#    if sys.platform == "linux" or sys.platform == "linux2":
#        cv.waitKey(1)
#    else:
#        cv.waitKey(400)
#
#    #print (i)
#print ("FPS: ",600/ticksum)
#print ("HitsScanned: ", countOfHits)
#if videoStream.recordBoole:
#    videoStream.out.release()
#videoStream.stop()
#videoStream.closeConnection()
# Drei Funktionen hier: Start CamCalib, StartColorCalib, StartGame