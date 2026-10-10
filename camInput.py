import cv2 as cv
from threading import Thread
import bilderkennung
import json

class WebcamVideoStream:
    def __init__(self,_main,record=False,szene='cam'):
        self._main = _main
        if szene == 'cam':
            self.outName = 'assets/camCalib.avi' #'assets/example.avi: 592 frames
        elif szene == 'color':
            self.outName = 'assets/colorCalib.avi'  # 'assets/example.avi: 592 frames
        else:
            self.outName = 'assets/game.avi'  # 'assets/example.avi: 592 frames
        self.stream = cv.VideoCapture(0)
        self.stream.set(cv.CAP_PROP_FPS,25)
        self.grabbed, self._main.camFrame = self.stream.read()
        self.new = True
        self.stopped = False

        self.recordBoole = record
        if self.recordBoole:
            print ("starting recording")
            self.size = (int(self.stream.get(3)), int(self.stream.get(4)))
            self.out = cv.VideoWriter(self.outName, cv.VideoWriter_fourcc(*'XVID'), 30.0, self.size)
        #self.laserErkennung = bilderkennung.LaserErkennung().start()

        self._main.camThread = Thread(target=self.update, args=()).start()


    def update(self):
        while True:
            if self.stopped:
                print ("ending thread")
                break
            (self.grabbed,self._main.camFrame)=self.stream.read()
            self._main.camFrameCropped=self._main.camFrame[self._main.cropOben:self._main.cropUnten,self._main.cropLinks:self._main.cropRechts]
            #if self._main.sceneColor:
            #    diffLinksRechts = self._main.cropRechts-self._main.cropLinks
            #    diffObenUnten = self._main.cropUnten-self._main.cropOben
            #    links = int(self._main.cropLinks +0.1*diffLinksRechts)
            #    rechts = int(self._main.cropLinks+0.4*diffLinksRechts)
            #    oben = int(self._main.cropOben+0.1*diffObenUnten)
            #    unten = int(self._main.cropOben + 0.4*diffObenUnten)
            #    self._main.camFrameCropped = self._main.camFrame[links:rechts,oben:unten]
            self._main.camFrameNew = True
            if self.recordBoole:
                self.out.write(self._main.camFrameCropped.frame)
            cv.waitKey(1)
    def read(self):
        return self.frame#[self.cropCoords[2]:self.cropCoords[3],self.cropCoords[0]:self.cropCoords[1]]
    def stop(self):
        self.stopped = True
    def closeConnection(self):
        if self.recordBoole:
            self.out.release()
            print ("ended recording")
            cv.waitKey(1)
        self.stop()
        self.stream.release()
        cv.destroyAllWindows()

if __name__== "__main__":
    vs = WebcamVideoStream().start()
    #coords = [187,524,228,418]
    while vs.grabbed:
        cv.imshow('frame',vs.read())
        if cv.waitKey(1) == ord('q'):
            break
    vs.closeConnection()


cap = None
recordBoole = False
out = None
frame=None

#def InitializeCamInput(record=False,outName ='assets/camCalib.avi'):
#    global cap
#    global recordBoole
#    global out
#    cap = cv.VideoCapture(0)
#    cap.set(cv.CAP_PROP_FPS,25)
#    size = (int(cap.get(3)),int(cap.get(4)))
#    if not cap.isOpened():
#        print("Cannot open camera")
#        exit()
#    if record:
#        print ('starting recording')
#        recordBoole = record
#        out = cv.VideoWriter(outName, cv.VideoWriter_fourcc(*'XVID'), 30.0, size)
#    return cap
#
#def GetFrame(camCropCoords):
#    global frame
#    if cap.isOpened():
#        cap.set(cv.CAP_PROP_FPS,25)
#        ret, frame = cap.read()
#        if not ret:
#            print("Can't receive frame (stream end?). Exiting ...")
#            return None
#        if recordBoole:
#            out.write(frame)
#        return frame[camCropCoords[2]:camCropCoords[3],camCropCoords[0]:camCropCoords[1]]
#
#def CloseCamConnection():
#    global cap
#    try:
#        cap.release()
#    except:
#        print("couldnt         cap.release()")
#    try:
#        cv.destroyAllWindows()
#    except:
#        print("couldnt        cv.destroyAllWindows()")
#    if recordBoole:
#        out.release()
#        print ("ended recording")
#
##if __name__== "__main__":
##
##    InitializeCamInput(record=False,outName='outputStandalone2.avi')
##    coords = [187,524,228,418]#[175:525,145:345]
##    while True:
##        frame = GetFrame(coords)
##        print("imshow caminput")
##        cv.imshow('frame',frame)
##        if cv.waitKey(20) == ord('q'):
##            break
##    CloseCamConnection()