import tkinter as tk
import json
import time
from PIL import ImageTk
from PIL import Image
import sys
import numpy as np
import GameManager

global config
with open("config.json") as json_data_file:
    config = json.load(json_data_file)


class GUIManager:
    def __init__(self, config):
        self.root = tk.Tk()
        self.szene = "select"
        self.root.resizable(0, 0)
        self.root.wm_attributes("-topmost", 1)
        self.root.title("AimTrainer")
        # self.root.bind("<Button>", self.click_handler)
        self.config = config
        self.beamerResolution = config["hardware"]["beamerResolution"]
        #self.LoadSzeneSelect()
        #self.canvas.pack(side="right")
        self.mainFrame = tk.Frame(self.root)
        self.mainFrame.pack()
        self.scene="select"
        self.activeScene = SceneSelect(self)


        #self.LoadSzeneSelect()
    def LoadScene(self):
        self.ClearRoot()
        if self.scene =="select":
            self.activeScene = SceneSelect(self)
        elif self.scene =="camera":
            self.activeScene = SceneCameraCalibration(self)
        elif self.scene =="color":
            self.activeScene = SceneColorCalibration(self)
        elif self.scene =="game":
            self.activeScene = SceneGame(self)
        self.root.update()


    def LoadSzeneSelect(self):
        self.scene = "select"
        self.LoadScene()
        #self.ClearRoot()
#
        #self.activeGame = False
        #self.activeCam = True
        #self.activeMask = False
#
#
        #self.canvasFrame = tk.Frame(self.mainFrame)
        #self.canvasFrame.pack()
        #self.canvas = tk.Canvas(self.canvasFrame, width=self.beamerResolution[0], height=self.beamerResolution[1], bd=0,
        #                        highlightthickness=0)
        #self.canvas.config(bg="black")
        #self.canvas.pack()
        #self.canvas.config(height=self.beamerResolution[1]*3/4)
        #self.buttonFrame = tk.Frame(self.mainFrame)
        #self.buttonFrame.pack(side="bottom")
        #self.buttonCam = tk.Button(self.buttonFrame, command=self.LoadSzeneCamera, text="Calibrate Camera")
        #self.buttonCam.pack(side="left")
        #self.buttonColor = tk.Button(self.buttonFrame,command=self.LoadSzeneColor,text="Calibrate Color")
        #self.buttonColor.pack(side="left")
        #self.buttonGame = tk.Button(self.buttonFrame,command=self.LoadSzeneGameMenu,text="Start Game")
        #self.buttonGame.pack(side="right")
        #if sys.platform == "linux" or sys.platform == "linux2":
        #    self.root.geometry("+725+0")
        #else:
        #    self.root.geometry("+725+0")

    def LoadSzeneCamera(self):
        self.scene="camera"
        self.LoadScene()
        return



    def LoadSzeneColor(self):
        self.scene = "color"
        self.LoadScene()
      #  self.ClearRoot()
#
      #  self.activeGame = True
      #  self.activeCam = True
      #  self.activeMask = True
#
      #  self.root.bind("<Button>", self.ClickHandlerColor)
      #  hsv = config["calibration"]["colorArray"]
#
      #  print ("load color")
#
      #  self.rightFrame = tk.Frame(self.mainFrame)
      #  self.rightFrame.pack(side="right")
#
      #  self.leftFrame = tk.Frame(self.mainFrame)
      #  self.leftFrame.pack(side="left")
#
      #  self.rbFrame = tk.Frame(self.rightFrame)
      #  self.rbFrame.pack(side="bottom")
#
      #  self.rtFrame = tk.Frame(self.rightFrame)
      #  self.rtFrame.pack(side="top")
      #  self.lbFrame = tk.Frame(self.leftFrame)
      #  self.lbFrame.pack(side="bottom")
      #  self.ltFrame = tk.Frame(self.leftFrame)
      #  self.ltFrame.pack(side="top")
#
      #  self.imgCam = Image.open('assets/mockCam.png')
      #  self.resizeY = int(np.floor(self.beamerResolution[1] / 2))
      #  self.resizeX = int(np.floor(self.beamerResolution[0] / 2))
      #  self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
      #  # self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize())
      #  self.imgCam = ImageTk.PhotoImage(self.imgCam)
      #  self.panelCam = tk.Label(self.rtFrame, image=self.imgCam)
      #  self.panelCam.pack()
#
      #  self.imgMask = ImageTk.PhotoImage(Image.open('assets/mockMask.png').resize((self.resizeX, self.resizeY)))
      #  self.panelMask = tk.Label(self.rbFrame, image=self.imgMask)
      #  self.panelMask.pack()
#
      #  # print (self.resizeX,self.resizeY)
      #  self.canvasGame = tk.Canvas(self.ltFrame, width=self.resizeX, height=self.resizeY, bd=0, highlightthickness=0)
      #  self.canvasGame.config(bg="black")
      #  self.canvasGame.pack()
#
      #  #self.root.update()
      #  #self.root.update_idletasks()
      #  #self.objHandler = game.ObjectHandler(self.canvasGame, "strafe")
#
      #  self.sliderFrame = tk.Frame(self.lbFrame)
      #  self.sliderFrame.pack()
      #  self.hmin = tk.Scale(self.sliderFrame, from_=0, to_=360, tickinterval=5)
      #  self.hmin.set(hsv[0][0])
      #  self.hmin.pack(side="left")
      #  self.hmax = tk.Scale(self.sliderFrame, from_=0, to_=360, tickinterval=5)
      #  self.hmax.set(hsv[1][0])
      #  self.hmax.pack(side="left")
      #  self.smin = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
      #  self.smin.set(hsv[0][1])
      #  self.smin.pack(side="left")
      #  self.smax = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
      #  self.smax.set(hsv[1][1])
      #  self.smax.pack(side="left")
      #  self.vmin = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
      #  self.vmin.set(hsv[0][2])
      #  self.vmin.pack(side="left")
      #  self.vmax = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
      #  self.vmax.set(hsv[1][2])
      #  self.vmax.pack(side="left")
#
      #  self.buttonReturn = tk.Button(self.sliderFrame, command=self.LoadSzeneSelect, text="Return")
      #  self.buttonReturn.pack(side="right")
      #  self.buttonSave = tk.Button(self.sliderFrame, command=self.SaveColorToConfig, text="Save")
      #  self.buttonSave.pack(side="right")
#
      #  if sys.platform == "linux" or sys.platform == "linux2":
      #      self.root.geometry("+{}+0".format(725))
      #  else:
      #      self.root.geometry("+{}+0".format(725))
      #  self.root.update()


    def LoadSzeneGameMenu(self):
        self.scene = "game"
        self.LoadScene()

    def ClearRoot(self):
        self.activeScene.ShutDown()
        self.mainFrame.destroy()
        self.root.update()
        self.mainFrame = tk.Frame(self.root)
        self.mainFrame.pack()


class Scene:
    def __init__(self,guiManager):
        self.guiManager = guiManager
        self.config = guiManager.config
        self.beamerResolution = config["hardware"]["beamerResolution"]
        return

    def Update(self,tick):
        print(tick)
        return

    def ShutDown(self):
        return

class SceneSelect(Scene):
    def __init__(self,guiManager):
        super().__init__(guiManager)

        print("Class SceneSelection created")
        self.canvasFrame = tk.Frame(guiManager.mainFrame)
        self.canvasFrame.pack()
        self.canvas = tk.Canvas(self.canvasFrame, width=self.beamerResolution[0], height=self.beamerResolution[1], bd=0,
                                highlightthickness=0)
        self.canvas.config(bg="black")
        self.canvas.pack()
        self.canvas.config(height=self.beamerResolution[1] * 3 / 4)
        self.buttonFrame = tk.Frame(guiManager.mainFrame)
        self.buttonFrame.pack(side="bottom")
        self.buttonCam = tk.Button(self.buttonFrame, command=self.ButtonCamera, text="Calibrate Camera")
        self.buttonCam.pack(side="left")
        self.buttonColor = tk.Button(self.buttonFrame, command=guiManager.LoadSzeneColor, text="Calibrate Color")
        self.buttonColor.pack(side="left")
        self.buttonGame = tk.Button(self.buttonFrame, command=guiManager.LoadSzeneGameMenu, text="Start Game")
        self.buttonGame.pack(side="right")
        if sys.platform == "linux" or sys.platform == "linux2":
            guiManager.root.geometry("+725+0")
        else:
            guiManager.root.geometry("+725+0")

    def ButtonCamera(self):
        self.guiManager.scene = "camera"
        self.guiManager.LoadScene()
        return

    def ButtonColor(self):
        self.guiManager.scene = "color"
        self.guiManager.LoadScene()
        return

    def ButtonGame(self):
        self.guiManager.scene = "game"
        self.guiManager.LoadScene()
        return

class SceneCameraCalibration(Scene):
    def __init__(self,guiManager):
        super().__init__(guiManager)

        print("Class SceneCamera created")
        self.state = "lu"
        guiManager.root.bind("<Button>", self.ClickHandlerCamera)
        self.canvas = tk.Canvas(guiManager.mainFrame, width=self.beamerResolution[0], height=self.beamerResolution[1], bd=0,
                                highlightthickness=0)
        self.canvas.config(bg="black")
        self.canvas.pack(side="right")
        # print (beamerResolution)
        p1 = [self.beamerResolution[0] * 0.1, self.beamerResolution[1] * 0.9]
        self.canvas.create_rectangle(p1[0] - 10, p1[1] - 2, p1[0] + 10, p1[1] + 2, fill='white')
        self.canvas.create_rectangle(p1[0] - 2, p1[1] - 10, p1[0] + 2, p1[1] + 10, fill='white')
        p2 = [self.beamerResolution[0] * 0.9, self.beamerResolution[1] * 0.9]
        self.canvas.create_rectangle(p2[0] - 10, p2[1] - 2, p2[0] + 10, p2[1] + 2, fill='white')
        self.canvas.create_rectangle(p2[0] - 2, p2[1] - 10, p2[0] + 2, p2[1] + 10, fill='white')
        p3 = [self.beamerResolution[0] * 0.9, self.beamerResolution[1] * 0.1]
        self.canvas.create_rectangle(p3[0] - 10, p3[1] - 2, p3[0] + 10, p3[1] + 2, fill='white')
        self.canvas.create_rectangle(p3[0] - 2, p3[1] - 10, p3[0] + 2, p3[1] + 10, fill='white')
        p4 = [self.beamerResolution[0] * 0.1, self.beamerResolution[1] * 0.1]
        self.canvas.create_rectangle(p4[0] - 10, p4[1] - 2, p4[0] + 10, p4[1] + 2, fill='white')
        self.canvas.create_rectangle(p4[0] - 2, p4[1] - 10, p4[0] + 2, p4[1] + 10, fill='white')
        self.textID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] / 2,
                                              text="Links unten",
                                              fill="green", font="Helvetica 70")

        self.imgCam = Image.open('assets/mockCam.png')
        # self.resizeY = int(np.floor(beamerResolution[1]))
        # self.resizeX = int(np.floor(self.imgCam.size[0] / self.imgCam.size[1] * self.resizeY))
        # print(self.resizeY, self.resizeX)
        # self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        # self.imageSize=self.imgCam.width()
        self.panelCam = tk.Label(guiManager.mainFrame, image=self.imgCam)
        self.panelCam.pack(side="left", anchor="nw")
        self.buttonReturn = tk.Button(guiManager.mainFrame, command=guiManager.LoadSzeneSelect, text="Return")
        self.buttonReturn.pack(side="left")

        if sys.platform == "linux" or sys.platform == "linux2":
            guiManager.root.geometry("+{}+0".format(725 - self.imgCam.width()))
        else:
            guiManager.root.geometry("+{}+0".format(725 - self.imgCam.width()))
        guiManager.root.update()

    def ClickHandlerCamera(self, event):
        print("button in cam", event)


class SceneColorCalibration(Scene):
    def __init__(self,guiManager):
        super().__init__(guiManager)

        print("Class SceneColorCalibration created")
        guiManager.root.bind("<Button>", self.ClickHandlerColor)
        hsv = config["calibration"]["colorArray"]

        print("load color")

        self.rightFrame = tk.Frame(guiManager.mainFrame)
        self.rightFrame.pack(side="right", anchor="e")

        self.leftFrame = tk.Frame(guiManager.mainFrame)
        self.leftFrame.pack(side="left",anchor="nw")

        self.rbFrame = tk.Frame(self.rightFrame)
        self.rbFrame.pack(side="bottom",anchor="s")

        self.rtFrame = tk.Frame(self.rightFrame)
        self.rtFrame.pack(side="top",anchor="n")
        self.lbFrame = tk.Frame(self.leftFrame)
        self.lbFrame.pack(side="bottom",anchor="s")
        self.ltFrame = tk.Frame(self.leftFrame)
        self.ltFrame.pack(side="top",anchor="nw")

        self.imgCam = Image.open('assets/mockCam.png')
        self.resizeY = int(np.floor(self.beamerResolution[1] / 2))
        self.resizeX = int(np.floor(self.beamerResolution[0] / 2))
        self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
        # self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize())
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        self.panelCam = tk.Label(self.rtFrame, image=self.imgCam)
        self.panelCam.pack()

        self.imgMask = ImageTk.PhotoImage(Image.open('assets/mockMask.png').resize((self.resizeX, self.resizeY)))
        self.panelMask = tk.Label(self.rbFrame, image=self.imgMask)
        self.panelMask.pack()

        # print (self.resizeX,self.resizeY)
        self.canvasGame = tk.Canvas(self.ltFrame, width=self.resizeX, height=self.resizeY, bd=0, highlightthickness=0)
        self.canvasGame.config(bg="black")
        self.canvasGame.pack(anchor="nw")


        # self.root.update()
        # self.root.update_idletasks()
        # self.objHandler = game.ObjectHandler(self.canvasGame, "strafe")

        self.sliderFrame = tk.Frame(self.lbFrame)
        self.sliderFrame.pack()
        self.hmin = tk.Scale(self.sliderFrame, from_=0, to_=360, tickinterval=5)
        self.hmin.set(hsv[0][0])
        self.hmin.pack(side="left")
        self.hmax = tk.Scale(self.sliderFrame, from_=0, to_=360, tickinterval=5)
        self.hmax.set(hsv[1][0])
        self.hmax.pack(side="left")
        self.smin = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
        self.smin.set(hsv[0][1])
        self.smin.pack(side="left")
        self.smax = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
        self.smax.set(hsv[1][1])
        self.smax.pack(side="left")
        self.vmin = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
        self.vmin.set(hsv[0][2])
        self.vmin.pack(side="left")
        self.vmax = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
        self.vmax.set(hsv[1][2])
        self.vmax.pack(side="left")

        self.buttonReturn = tk.Button(self.sliderFrame, command=guiManager.LoadSzeneSelect, text="Return")
        self.buttonReturn.pack(side="right")
        self.buttonSave = tk.Button(self.sliderFrame, command=self.SaveColorToConfig, text="Save")
        self.buttonSave.pack(side="right")

        if sys.platform == "linux" or sys.platform == "linux2":
            guiManager.root.geometry("+{}+0".format(725))
        else:
            guiManager.root.geometry("+{}+0".format(725))
        guiManager.root.update()

    def ClickHandlerColor(self,event):
        print ("button in color",event)

    def SaveColorToConfig(self):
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


class SceneGame(Scene):
    def __init__(self,guiManager):
        super().__init__(guiManager)

        print ("Class Scene Game Selected")
        guiManager.root.bind("<Button>", self.ClickHandlerGame)

        self.canvas = tk.Canvas(guiManager.mainFrame, width=self.beamerResolution[0], height=self.beamerResolution[1], bd=0, highlightthickness=0)
        self.canvas.config(bg="black")
        self.canvas.pack(side="top")

        self.objHandler = GameManager.ObjectHandler(self.canvas, self.config)


    def ClickHandlerGame(self,event):
        #self.objHandler.CheckForHit(event.x, event.y)
        print ("button in game",event)


if __name__== "__main__":
    guiManager = GUIManager(config)

    while True:
        time.sleep(0.02)
        #guiManager.canvas.update_idletasks()
        #guiManager.canvas.update()
        guiManager.root.update_idletasks()
        guiManager.root.update()

        pass
