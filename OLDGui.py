import tkinter as tk
#import PIL
from PIL import ImageTk
from PIL import Image
import GameManager
import numpy as np
import sys
import time

class GUIManager:
    def __init__(self,config):
        self.root = tk.Tk()
        self.szene = "select"
        self.root.resizable(0, 0)
        self.root.wm_attributes("-topmost", 1)
        #self.root.bind("<Button>", self.click_handler)
        self. beamerResolution = config["hardware"]["beamerResolution"]

    def ClearRoot(self):

        _list = self.root.winfo_children()
        for item in _list:
            if item.winfo_children():
                _list.extend(item.winfo_children())
        for item in _list:
            item.pack_forget()


    def SzeneSelection(self):

        self.canvasSelection = tk.Canvas(self.root, width=self.beamerResolution[0], height=self.beamerResolution[1], bd=0,
                                    highlightthickness=0)
        self.tkwidgets.append(self.canvasSelection)
        self.canvasSelection.config(bg="black")
        self.canvasSelection.pack(side="right")
        self.buttonCam = tk.Button(self.canvasSelection, command=self.SaveToConfig, text="Save")
        self.button.pack(side="right")
        self.vmax.pack(side="left")




class GUIManagerCamCalib:
    def __init__(self,config,movement='linear'):
        beamerResolution = config["hardware"]["beamerResolution"]
        self.config = config
        self.state="lu"
        self.root = tk.Tk()
        self.root.title("AimTrainer: CamCalib")
        self.root.resizable(0, 0)
        self.root.wm_attributes("-topmost", 1)
        self.root.bind("<Button>", self.click_handler)
        #print (platform)
        #if platform == "linux" or platform == "linux2":
        #    self.root.attributes('-zoomed',True)
        #elif platform == "win32":
        #    self.root.attributes('-fullscreen',True)

        self.canvasGame = tk.Canvas(self.root, width=beamerResolution[0], height=beamerResolution[1], bd=0, highlightthickness=0)
        self.canvasGame.config(bg="black")
        self.canvasGame.pack(side="right")
        #print (beamerResolution)
        p1 = [beamerResolution[0]*0.1,beamerResolution[1]*0.9]
        self.canvasGame.create_rectangle(p1[0]-10,p1[1]-2,p1[0]+10,p1[1]+2,fill='white')
        self.canvasGame.create_rectangle(p1[0]-2,p1[1]-10,p1[0]+2,p1[1]+10,fill='white')
        p2 = [beamerResolution[0]*0.9,beamerResolution[1]*0.9]
        self.canvasGame.create_rectangle(p2[0]-10,p2[1]-2,p2[0]+10,p2[1]+2,fill='white')
        self.canvasGame.create_rectangle(p2[0]-2,p2[1]-10,p2[0]+2,p2[1]+10,fill='white')
        p3 = [beamerResolution[0] * 0.9, beamerResolution[1] * 0.1]
        self.canvasGame.create_rectangle(p3[0]-10,p3[1]-2,p3[0]+10,p3[1]+2,fill='white')
        self.canvasGame.create_rectangle(p3[0]-2,p3[1]-10,p3[0]+2,p3[1]+10,fill='white')
        p4 = [beamerResolution[0] * 0.1, beamerResolution[1] * 0.1]
        self.canvasGame.create_rectangle(p4[0]-10,p4[1]-2,p4[0]+10,p4[1]+2,fill='white')
        self.canvasGame.create_rectangle(p4[0]-2,p4[1]-10,p4[0]+2,p4[1]+10,fill='white')
        self.textID = self.canvasGame.create_text(beamerResolution[0]/2,beamerResolution[1]/2,text="Links unten",fill="green",font="Helvetica 70")

        self.imgCam = Image.open('assets/mockCam.png')

        #self.resizeY = int(np.floor(beamerResolution[1]))
        #self.resizeX = int(np.floor(self.imgCam.size[0] / self.imgCam.size[1] * self.resizeY))
        #print(self.resizeY, self.resizeX)
        #self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam = tk.Label(self.root, image=self.imgCam)
        self.panelCam.pack(side="left",anchor="nw")

        self.root.update()
        return


    def UpdateCanvas(self,tick):
        self.canvasGame.update()
        self.root.update_idletasks()
        self.root.update()
    def UpdateCamFrame(self, frame):
        # self.imgCam = frame[0:int(np.floor(len(frame[0]))),:]
        self.imgCam = Image.fromarray(frame)
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam.configure(image=self.imgCam)
        self.panelCam.image = self.imgCam
        return
    def UpdateGUI(self, tick,camFrame, maskFrame,crop):
        self.UpdateCanvas(tick)
        if camFrame is not None:
            self.UpdateCamFrame(camFrame)
        return


    def click_handler(self,event):
        if self.state == "lu":
            print (event.x,event.y)
            self.config["calibration"]["linksunten"]=[event.x,event.y]
            self.state = "ru"
            self.canvasGame.itemconfigure(self.textID, text ="Rechts unten")
        elif self.state=="ru":
            print(event.x, event.y)
            self.config["calibration"]["rechtsunten"] = [event.x, event.y]
            self.state = "ro"
            self.canvasGame.itemconfigure(self.textID, text="Rechts oben")
        elif self.state=="ro":
            print(event.x, event.y)
            self.config["calibration"]["rechtsoben"] = [event.x, event.y]
            self.state = "lo"
            self.canvasGame.itemconfigure(self.textID, text="Links oben")
        elif self.state == "lo":
            self.config["calibration"]["linksoben"] = [event.x, event.y]
            self.state ="lu"

            import json
            with open("config.json", "w") as outfile:
                json.dump(self.config, outfile)
            self.canvasGame.itemconfigure(self.textID, text="Configuration saved")


class GUIManagerColorCalib:
    def __init__(self,config):
        self.config = config
        beamerResolution = config["hardware"]["beamerResolution"]
        hsv = config["calibration"]["colorArray"]
        #print (hsv)
        self.root = tk.Tk()
        self.root.title("AimTrainer")
        self.root.resizable(0, 0)
        self.root.wm_attributes("-topmost", 1)
        #print (platform)
        #if platform == "linux" or platform == "linux2":
        #    self.root.attributes('-zoomed',True)
        #elif platform == "win32":
        #    self.root.attributes('-fullscreen',True)
        self.rightFrame = tk.Frame(self.root)
        self.rightFrame.pack(side="right")
        #self.canvasGame = tk.Canvas(self.root, width=beamerResolution[0]/3*2, height=beamerResolution[1], bd=0, highlightthickness=0)
        self.root.update()


        self.imgCam = Image.open('assets/mockCam.png')
        self.resizeY = int(np.floor(beamerResolution[1]/2))
        self.resizeX = int(np.floor(beamerResolution[0]/2))
        self.imgCam = self.imgCam.resize((self.resizeX,self.resizeY))
        #self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize())
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam = tk.Label(self.rightFrame, image=self.imgCam)
        self.panelCam.pack(side="top")

        self.imgMask = ImageTk.PhotoImage(Image.open('assets/mockMask.png').resize((self.resizeX,self.resizeY)))
        self.panelMask = tk.Label(self.rightFrame, image=self.imgMask)
        self.panelMask.pack(side="bottom")

        #print (self.resizeX,self.resizeY)
        self.canvasGame = tk.Canvas(self.root, width=self.resizeX, height=self.resizeY, bd=0,highlightthickness=0)
        self.canvasGame.config(bg="black")
        self.canvasGame.pack(side="top")

        self.root.update()
        self.root.update_idletasks()
        self.objHandler = GameManager.ObjectHandler(self.canvasGame, "strafe")

        self.sliderFrame = tk.Frame(self.root)
        self.sliderFrame.pack()
        self.hmin = tk.Scale(self.sliderFrame,from_=0,to_=360,tickinterval=5)
        self.hmin.set(hsv[0][0])
        self.hmin.pack(side = "left")
        self.hmax = tk.Scale(self.sliderFrame,from_=0,to_=360,tickinterval=5)
        self.hmax.set(hsv[1][0])
        self.hmax.pack(side = "left")
        self.smin = tk.Scale(self.sliderFrame, from_=0, to_=255,tickinterval=5)
        self.smin.set(hsv[0][1])
        self.smin.pack(side = "left")
        self.smax = tk.Scale(self.sliderFrame, from_=0, to_=255,tickinterval=5)
        self.smax.set(hsv[1][1])
        self.smax.pack(side = "left")
        self.vmin = tk.Scale(self.sliderFrame, from_=0, to_=255,tickinterval=5)
        self.vmin.set(hsv[0][ 2])
        self.vmin.pack(side = "left")
        self.vmax = tk.Scale(self.sliderFrame, from_=0, to_=255,tickinterval=5)
        self.vmax.set(hsv[1][2])

        self.button = tk.Button(self.sliderFrame,command=self.SaveToConfig,text="Save")
        self.button.pack(side="right")
        self.vmax.pack(side = "left")

        return

    def SaveToConfig(self):
        self.config["calibration"]["colorArray"][0][0]=self.hmin.get()
        self.config["calibration"]["colorArray"][0][1]=self.smin.get()
        self.config["calibration"]["colorArray"][0][2]=self.vmin.get()
        self.config["calibration"]["colorArray"][1][0] = self.hmax.get()
        self.config["calibration"]["colorArray"][1][1] = self.smax.get()
        self.config["calibration"]["colorArray"][1][2] = self.vmax.get()
        print(self.config["calibration"]["colorArray"])

        import json
        with open("config.json", "w") as outfile:
            json.dump(self.config, outfile)

    def UpdateCanvas(self,tick):
        self.objHandler.UpdateObjects(tick)
        self.canvasGame.update()
        self.root.update_idletasks()
        self.root.update()
    def UpdateCamFrame(self,frame,crop):
        self.camLinks =int(np.floor(crop[3]*0.05+crop[2]*0.95))
        self.camRechts =int(np.floor(crop[3]*0.45+crop[2]*0.45))
        self.camOben =int(np.floor(crop[1]*0.1+crop[0]*0.9))
        self.camUnten =int(np.floor(crop[1]*0.45+crop[0]*0.45))
        #print (self.camRechts,self.camUnten)

        #self.imgCam = frame[0:int(np.floor(len(frame[0]))),:]
        self.imgCam = Image.fromarray(frame[self.camLinks:self.camRechts,self.camOben:self.camUnten]).resize((int(self.resizeX),self.resizeY))
        #self.imgCam = Image.fromarray(frame[crop[2]:crop[3],crop[0]:crop[1]]).resize((int(self.resizeX),self.resizeY))
        #self.imgCam = Image.fromarray(frame[:,0:int(np.floor(len(frame[0])))]).resize((int(self.resizeX),self.resizeY))

        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam.configure(image=self.imgCam)
        self.panelCam.image = self.imgCam
        return
    def UpdateMaskFrame(self,frame):
        self.imgMask = Image.fromarray(frame[:, 0:int(np.floor(len(frame[0])))]).resize(
            (int(self.resizeX ), self.resizeY))
        self.imgMask = ImageTk.PhotoImage(self.imgMask)
        self.panelMask.configure(image=self.imgMask)
        self.panelMask.image = self.imgMask
        return
    def UpdateSliders(self):
            if self.hmin.get() > self.hmax.get():
                self.hmax.set(self.hmin.get())
            if self.smin.get() > self.smax.get():
                self.smax.set(self.smin.get())
            if self.vmin.get() > self.vmax.get():
                self.vmax.set(self.vmin.get())
    def UpdateGUI(self, tick,camFrame, maskFrame,crop):
        if camFrame is not None:
            self.UpdateCamFrame(camFrame,crop)
        if maskFrame is not None:
            self.UpdateMaskFrame(maskFrame)
        self.UpdateSliders()
        self.UpdateCanvas(tick)

class GUIManagerGame:
    def __init__(self,config,gameType = 'duck'):
        beamerResolution = config["hardware"]["beamerResolution"]
        self.config = config
        self.root = tk.Tk()
        self.root.title("AimTrainer")
        self.root.attributes('-type','dock')
        self.root.resizable(0, 0)
        self.root.wm_attributes("-topmost", 1)
        self.root.bind("<Button>", self.click_handler)
        #    self.root.attributes('-zoomed',True)
        #elif platform == "win32":
        #    self.root.attributes('-fullscreen',True)

        self.leftFrame = tk.Frame(self.root)
        self.leftFrame.pack(side="left")
        # self.canvasGame = tk.Canvas(self.root, width=beamerResolution[0]/3*2, height=beamerResolution[1], bd=0, highlightthickness=0)
        self.root.update()

        self.imgCam = Image.open('assets/mockCam.png')
        self.resizeY = int(np.floor(beamerResolution[1] / 2))
        self.resizeX = int(np.floor(beamerResolution[0] / 2))
        self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
        # self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize())
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam = tk.Label(self.leftFrame, image=self.imgCam)
        self.panelCam.pack(side="top")

        self.imgMask = ImageTk.PhotoImage(Image.open('assets/mockMask.png').resize((self.resizeX, self.resizeY)))
        self.panelMask = tk.Label(self.leftFrame, image=self.imgMask)
        self.panelMask.pack(side="bottom")
        self.canvasGame = tk.Canvas(self.root, width=beamerResolution[0], height=beamerResolution[1], bd=0, highlightthickness=0)
        self.canvasGame.config(bg="black")
        self.canvasGame.pack(side="right")
        self.root.update()
        self.objHandler = GameManager.ObjectHandler(self.canvasGame, config= self.config, gameType=gameType)
        print(sys.platform)
        # print (platform)
        if sys.platform == "linux" or sys.platform == "linux2":
            self.root.geometry("+725+0")
        return

    def UpdateCanvas(self,tick):
        self.objHandler.UpdateObjects(tick)
        self.canvasGame.update()
        self.root.update_idletasks()
        self.root.update()
    def UpdateCamFrame(self,frame,crop):
        self.imgCam = Image.fromarray(frame[crop[2]:crop[3],crop[0]:crop[1]]).resize((int(self.resizeX),self.resizeY))
        #self.imgCam = Image.fromarray(frame[crop[2]:crop[3],crop[0]:crop[1]]).resize((int(self.resizeX),self.resizeY))
        #self.imgCam = Image.fromarray(frame[:,0:int(np.floor(len(frame[0])))]).resize((int(self.resizeX),self.resizeY))

        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam.configure(image=self.imgCam)
        self.panelCam.image = self.imgCam
        return
    def UpdateMaskFrame(self,frame):
        self.imgMask = Image.fromarray(frame).resize(
            (int(self.resizeX ), self.resizeY))
        self.imgMask = ImageTk.PhotoImage(self.imgMask)
        self.panelMask.configure(image=self.imgMask)
        self.panelMask.image = self.imgMask
        return
    def UpdateGUI(self, tick,camFrame, maskFrame,crop):
        self.UpdateCanvas(tick)
        if camFrame is not None:
            self.UpdateCamFrame(camFrame,crop)
        if maskFrame is not None:
            self.UpdateMaskFrame(maskFrame)
        return
    def click_handler(self,event):
        self.objHandler.CheckForHit(event.x, event.y)



if __name__== "__main__":
    #guiManager = GUIManagerColorCalib([720,480],np.array([[190,160,245],[360, 255, 255]]))
    #guiManagerCam = GUIManagerCamCalib((720,480))
    #guiManager = GUIManagerGame([1280,720],gameType='draw')
    guiManager = GUIManagerGame([1280, 720], gameType='mozambique')
    #guiManager = GUIManagerGame([1280, 720], gameType='strafe')
    #guiManager = GUIManagerGame([1280, 720], gameType='bounce')

    while True:
        guiManager.UpdateGUI(0.02,None,None,[1280,720,1,1])
        #guiManagerCam.UpdateCamFrame()
        time.sleep(0.02)
        guiManager.objHandler.ClearPositionHistories()

        pass


