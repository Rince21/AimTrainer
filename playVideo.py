import cv2 as cv
from threading import Thread
#import bilderkennung
import time

class WebcamVideoStream:
    def __init__(self,_main,szene):
        self._main = _main
        if szene == 'cam':
            self.stream = cv.VideoCapture('assets/camCalib.avi') #'assets/example.avi: 592 frames
        elif szene == 'color':
            self.stream = cv.VideoCapture('assets/game.avi')  # 'assets/example.avi: 592 frames
        else:
            self.stream = cv.VideoCapture('assets/game.avi')  # 'assets/example.avi: 592 frames
        self.grabbed, self.frame = self.stream.read()
        self.new = True
        self.stopped = False
        self.recordBoole= False
        #self.laserErkennung = bilderkennung.LaserErkennung().start()
        self._main.camThread = Thread(target=self.update, args=()).start()

    def update(self):
        while True:
            if self.stopped:            # denn self.new wird ev. langsamer auf False gestellt als
                return
            if self._main.camFrameNew == True:
                time.sleep(0.001)
            else:
                (self.grabbed,self._main.camFrame)=self.stream.read()

                #print(self.grabbed)
                if self.grabbed == True:
                    #self._main.camFrameCropped = self._main.camFrame[self._main.cropLinks:self._main.cropRechts,
                    #                             self._main.cropOben:self._main.cropUnten]
                    self._main.camFrameCropped = self._main.camFrame[self._main.cropOben:self._main.cropUnten,
                        self._main.cropLinks: self._main.cropRechts]
                    self._main.camFrameNew = True
                    time.sleep(0.5)
                else:
                    break

    def read(self):
        return self.frame
    def stop(self):
        self.stopped = True
    def closeConnection(self):
        cv.destroyAllWindows()
        self.stop()

if __name__== "__main__":
    i = 0
    vs = WebcamVideoStream().start()

    #coords = [187,524,228,418]
    while i < 211:
        if vs.new:

            cv.imshow('frame',vs.read())
            vs.new = False
            i +=1
            print (i)
            cv.waitKey(1)
            #cv.imshow('frame2',vs.read())
    vs.closeConnection()

