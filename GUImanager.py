import tkinter as tk
import json
import time
from PIL import Image, ImageTk
import sys
import numpy as np
import GameManager

global config
with open("config.json") as json_data_file:
    config = json.load(json_data_file)

GUITest = True

class GUIManager:
    def __init__(self, _main):
        self._main = _main
        self.LoadConfig()
        self.root = tk.Tk()
        if not GUITest:
            self.root.attributes('-type', 'dock')
        self.szene = "select"
        self.root.resizable(0, 0)
        self.root.wm_attributes("-topmost", 1)
        self.root.title("AimTrainer")
        self.root.configure(bg="black")
        self.root.attributes("-zoomed",True)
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
        self.LoadConfig()
        if not GUITest:
            self._main.LoadConfig()
            self._main.sceneColor = False
        if self.scene =="select":
            self.activeScene = SceneSelect(self)
        elif self.scene =="camera":
            self.activeScene = SceneCameraCalibration(self)
        elif self.scene =="color":
            self._main.sceneColor = True
            self.activeScene = SceneColorCalibration(self)
        elif self.scene =="lasertest":
            self.activeScene = SceneLasertest(self)
        elif self.scene =="game":
            self.activeScene = SceneGame(self)
        self.root.update()


    def LoadSzeneSelect(self):
        self.scene = "select"
        self.LoadScene()


    def LoadSzeneCamera(self):
        self.scene="camera"
        self.LoadScene()
        return


    def LoadSzeneColor(self):
        self.scene = "color"
        self.LoadScene()

    def LoadSzeneLaserTest(self):
        self.scene = "lasertest"
        self.LoadScene()


    def LoadSzeneGameMenu(self):
        self.scene = "game"
        self.LoadScene()

    def ClearRoot(self):
        self.activeScene.ShutDown()
        self.mainFrame.destroy()
        self.root.update()
        self.mainFrame = tk.Frame(self.root)
        self.mainFrame.pack()

    def LoadConfig(self):
        with open("config.json") as json_data_file:
            self.config = json.load(json_data_file)

    def Update(self,tick):
        #print ("Updating GUIManager")
        self.activeScene.Update(tick)
        self.root.update_idletasks()
        self.root.update()
        return

    def CheckCoords(self,coords):
        self.activeScene.CheckCoords(coords)
        return

class Scene:
    def __init__(self,guiManager):
        self.guiManager = guiManager
        self.config = guiManager.config
        self.beamerResolution = config["hardware"]["beamerResolution"]
        return

    def Update(self,tick):
        return

    def ShutDown(self):
        return

    def CheckCoords(self,coords):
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
        self.buttonColor = tk.Button(self.buttonFrame, command=guiManager.LoadSzeneLaserTest, text="Laser Test")
        self.buttonColor.pack(side="left")
        self.buttonGame = tk.Button(self.buttonFrame, command=guiManager.LoadSzeneGameMenu, text="Start Game")
        self.buttonGame.pack(side="right")

        if sys.platform == "linux" or sys.platform == "linux2":
            guiManager.root.geometry("+0+0")
            #guiManager.root.geometry("+725+0")
            #guiManager.root.geometry("+1450+0")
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
        buffer = self.config["calibration"]["areaReduction"]
        p1 = [self.beamerResolution[0] * buffer, self.beamerResolution[1] * (1-buffer)]
        self.canvas.create_rectangle(p1[0] - 10, p1[1] - 2, p1[0] + 10, p1[1] + 2, fill='white')
        self.canvas.create_rectangle(p1[0] - 2, p1[1] - 10, p1[0] + 2, p1[1] + 10, fill='white')
        p2 = [self.beamerResolution[0] * (1-buffer), self.beamerResolution[1] * (1-buffer)]
        self.canvas.create_rectangle(p2[0] - 10, p2[1] - 2, p2[0] + 10, p2[1] + 2, fill='white')
        self.canvas.create_rectangle(p2[0] - 2, p2[1] - 10, p2[0] + 2, p2[1] + 10, fill='white')
        p3 = [self.beamerResolution[0] * (1-buffer), self.beamerResolution[1] * buffer]
        self.canvas.create_rectangle(p3[0] - 10, p3[1] - 2, p3[0] + 10, p3[1] + 2, fill='white')
        self.canvas.create_rectangle(p3[0] - 2, p3[1] - 10, p3[0] + 2, p3[1] + 10, fill='white')
        p4 = [self.beamerResolution[0] * buffer, self.beamerResolution[1] * buffer]
        self.canvas.create_rectangle(p4[0] - 10, p4[1] - 2, p4[0] + 10, p4[1] + 2, fill='white')
        self.canvas.create_rectangle(p4[0] - 2, p4[1] - 10, p4[0] + 2, p4[1] + 10, fill='white')
        self.textID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] / 2,
                                              text="Links unten",
                                              fill="green", font="Helvetica 70")

        self.leftFrame = tk.Frame(guiManager.mainFrame)
        self.leftFrame.pack(side="left", anchor="nw")


        self.imgCam = Image.open('assets/mockCam.png')
        # self.resizeY = int(np.floor(beamerResolution[1]))
        # self.resizeX = int(np.floor(self.imgCam.size[0] / self.imgCam.size[1] * self.resizeY))
        # print(self.resizeY, self.resizeX)
        # self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
        self.imgCam = ImageTk.PhotoImage(self.imgCam)
        # self.imageSize=self.imgCam.width()
        self.panelCam = tk.Label(self.leftFrame, image=self.imgCam)
        self.panelCam.pack(side="top", anchor="n")
        self.panelCrop = tk.Label(self.leftFrame, image = self.imgCam)
        self.panelCrop.pack(side="bottom",anchor="s")
        self.buttonReturn = tk.Button(guiManager.mainFrame, command=guiManager.LoadSzeneSelect, text="Return")
        self.buttonReturn.pack(side="left")

        if sys.platform == "linux" or sys.platform == "linux2":
            guiManager.root.geometry("+{}-0".format(1280))
        else:
            guiManager.root.geometry("+{}+0".format(725 - self.imgCam.width()))
        guiManager.root.update()

    def ClickHandlerCamera(self, event):
        if self.guiManager.scene != "camera":
            return
        if self.state == "lu":
            print(event.x, event.y)
            self.config["calibration"]["linksunten"] = [event.x, event.y]
            self.state = "ru"
            self.canvas.itemconfigure(self.textID, text="Rechts unten")
        elif self.state == "ru":
            print(event.x, event.y)
            self.config["calibration"]["rechtsunten"] = [event.x, event.y]
            self.state = "ro"
            self.canvas.itemconfigure(self.textID, text="Rechts oben")
        elif self.state == "ro":
            print(event.x, event.y)
            self.config["calibration"]["rechtsoben"] = [event.x, event.y]
            self.state = "lo"
            self.canvas.itemconfigure(self.textID, text="Links oben")
        elif self.state == "lo":
            self.config["calibration"]["linksoben"] = [event.x, event.y]
            self.state = "lu"

            camCalibPoints = [self.config["calibration"]["linksunten"], self.config["calibration"]["rechtsunten"],
                              self.config["calibration"]["rechtsoben"], self.config["calibration"]["linksoben"]]
            print (camCalibPoints)
            camCalibBordersLROU = [max(camCalibPoints[0][1], camCalibPoints[3][1]),min(camCalibPoints[1][1], camCalibPoints[2][1]),max(camCalibPoints[2][0], camCalibPoints[3][0]),min(camCalibPoints[0][0], camCalibPoints[1][0])]
            print (camCalibBordersLROU)

            #250
            #281
            #592
            #272
            #583
            #89
            #[[250, 281], [592, 272], [583, 89], [248, 95]]
            #[281, 89, 583, 250]

            #links: min ( 250,248) = 250     [0][0], [3][0]
            #rechts:        max 592,583 = 592    [1][0], [2][0]
            #oben:   min(89,95) = 89 [2][1],[3][1]
            #unten max 281,272 = 281  [0][1] [1][1]
            #bordersLROU = [250,592, 89,281]

            self.config["calibration"]["cropLinks"] = min(camCalibPoints[0][0], camCalibPoints[3][0])
            self.config["calibration"]["cropRechts"] = min(camCalibPoints[1][0], camCalibPoints[2][0])
            self.config["calibration"]["cropOben"] = max(camCalibPoints[2][1], camCalibPoints[3][1])
            self.config["calibration"]["cropUnten"] = min(camCalibPoints[0][1], camCalibPoints[1][1])

            print (self.config["calibration"]["cropLinks"],self.config["calibration"]["cropRechts"],self.config["calibration"]["cropOben"],self.config["calibration"]["cropUnten"])


            import json
            with open("config.json", "w") as outfile:
                json.dump(self.config, outfile)
            self.canvas.itemconfigure(self.textID, text="Configuration saved")
            self.guiManager.LoadConfig()
            self.guiManager._main.LoadConfig()

    def Update(self,tick):
        if self.guiManager._main.camFrame is not None:
            self.imgCam = Image.fromarray(self.guiManager._main.camFrame)
            self.imgCam = ImageTk.PhotoImage(self.imgCam)
            self.panelCam.configure(image=self.imgCam)
            self.panelCam.image = self.imgCam
            self.imgCam = Image.fromarray(self.guiManager._main.camFrameCropped)
            self.imgCam = ImageTk.PhotoImage(self.imgCam)
            self.panelCrop.configure(image=self.imgCam)
            self.panelCrop.image = self.imgCam
        return

class SceneColorCalibration(Scene):
    def __init__(self,guiManager):
        super().__init__(guiManager)

        print("Class SceneColorCalibration created")
        guiManager.root.bind("<Button>", self.ClickHandlerColor)
        self.thresh = config["calibration"]["thresh"]

        print("load color")

        self.rightFrame = tk.Frame(guiManager.mainFrame,bg="black")
        self.rightFrame.pack(side="right", anchor="e")

        self.leftFrame = tk.Frame(guiManager.mainFrame,bg="black")
        self.leftFrame.pack(side="left",anchor="nw")

        self.rbFrame = tk.Frame(self.rightFrame,bg="black")
        self.rbFrame.pack(side="bottom",anchor="s")

        self.rtFrame = tk.Frame(self.rightFrame,bg="black")
        self.rtFrame.pack(side="top",anchor="n")
        self.lbFrame = tk.Frame(self.leftFrame,bg="black")
        self.lbFrame.pack(side="bottom",anchor="s")
        self.ltFrame = tk.Frame(self.leftFrame,bg="black")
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
        self.idOval = self.canvasGame.create_oval(self.resizeX/2-15, self.resizeY/2-15, self.resizeX/2+15, self.resizeY/2+15, fill='white')
        self.idOval2 = self.canvasGame.create_oval(self.resizeX / 4 - 15, self.resizeY / 2 - 15, self.resizeX / 4 + 15,
                                                  self.resizeY / 2 + 15, fill='cyan')
        self.idOval2 = self.canvasGame.create_oval(self.resizeX *3/ 4 - 30, self.resizeY / 2 - 30, self.resizeX *3/ 4 + 30,
                                                   self.resizeY / 2 + 30, fill='white')

        # self.root.update()
        # self.root.update_idletasks()
        # self.objHandler = game.ObjectHandler(self.canvasGame, "strafe")

        self.sliderFrame = tk.Frame(self.lbFrame)
        self.sliderFrame.pack()
        self.threshScale = tk.Scale(self.sliderFrame, from_=0, to_=255, tickinterval=5)
        self.threshScale.set(self.thresh)
        self.threshScale.pack(side="left")

        self.buttonReturn = tk.Button(self.sliderFrame, command=guiManager.LoadSzeneSelect, text="Return")
        self.buttonReturn.pack(side="right")
        self.buttonSave = tk.Button(self.sliderFrame, command=self.SaveColorToConfig, text="Save")
        self.buttonSave.pack(side="right")

        if sys.platform == "linux" or sys.platform == "linux2":
            self.guiManager.root.geometry("+{}-48".format(1400+1280-720))
        else:
            self.guiManager.root.geometry("+{}+0".format(725))
        self.guiManager.root.update()

    def Update(self,tick):
        self.guiManager._main.colorThresh = self.threshScale.get()
        if self.guiManager._main.camFrame is not None:
            self.imgCam = Image.fromarray(self.guiManager._main.camFrameCropped) #wo wird das bild geviertelt?
            self.imgCam = self.imgCam.crop([0,0,self.imgCam.size[0]/2,self.imgCam.size[1]/2])
            self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
            self.imgCam = ImageTk.PhotoImage(self.imgCam)
            self.panelCam.configure(image=self.imgCam)
            self.panelCam.image = self.imgCam
        if self.guiManager._main.maskFrame is not None:
            self.imgCam = Image.fromarray(self.guiManager._main.maskFrame)
            self.imgCam = self.imgCam.crop([0,0,self.imgCam.size[0]/2,self.imgCam.size[1]/2])
            self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
            self.imgCam = ImageTk.PhotoImage(self.imgCam)
            self.panelMask.configure(image=self.imgCam)
            self.panelMask.image = self.imgCam
        return

    def ClickHandlerColor(self,event):
        print ("button in color",event)

    def SaveColorToConfig(self):
        self.config["calibration"]["thresh"]=self.threshScale.get()

        import json
        with open("config.json", "w") as outfile:
            json.dump(self.config, outfile)

class SceneLasertest(Scene):

    def __init__(self, guiManager):
        super().__init__(guiManager)
        print("Class Scene LaserTest Selected")
        guiManager.root.bind("<Button>", self.ClickHandler)
        # print("beamer res:",self.beamerResolution)
        self.rightFrame = tk.Frame(guiManager.mainFrame)
        self.rightFrame.pack(side="right", anchor="e")
        self.canvas = tk.Canvas(self.rightFrame, width=self.beamerResolution[0], height=self.beamerResolution[1],
                                bd=0, highlightthickness=0)
        self.canvas.config(bg="black")
        self.canvas.pack(side="top")

        print ("Beamer: ",self.beamerResolution)

        self.decal = self.canvas.create_oval(-4, -4, 4, 4, fill='white')
        print (self.decal)

        buffer = self.config["calibration"]["areaReduction"]
        crossL = 15
        crossW = 3
        p1 = [self.beamerResolution[0] * buffer, self.beamerResolution[1] * (1 - buffer)]
        self.canvas.create_rectangle(p1[0] - crossL, p1[1] - crossW, p1[0] + crossL, p1[1] + crossW, fill='white')
        self.canvas.create_rectangle(p1[0] - crossW, p1[1] - crossL, p1[0] + crossW, p1[1] + crossL, fill='white')
        p2 = [self.beamerResolution[0] * (1 - buffer), self.beamerResolution[1] * (1 - buffer)]
        self.canvas.create_rectangle(p2[0] - crossL, p2[1] - crossW, p2[0] + crossL, p2[1] + crossW, fill='white')
        self.canvas.create_rectangle(p2[0] - crossW, p2[1] - crossL, p2[0] + crossW, p2[1] + crossL, fill='white')
        p3 = [self.beamerResolution[0] * (1 - buffer), self.beamerResolution[1] * buffer]
        self.canvas.create_rectangle(p3[0] - crossL, p3[1] - crossW, p3[0] + crossL, p3[1] + crossW, fill='white')
        self.canvas.create_rectangle(p3[0] - crossW, p3[1] - crossL, p3[0] + crossW, p3[1] + crossL, fill='white')
        p4 = [self.beamerResolution[0] * buffer, self.beamerResolution[1] * buffer]
        self.canvas.create_rectangle(p4[0] - crossL, p4[1] - crossW, p4[0] + crossL, p4[1] + crossW, fill='white')
        self.canvas.create_rectangle(p4[0] - crossW, p4[1] - crossL, p4[0] + crossW, p4[1] + crossL, fill='white')

        text = "AreaRed: "+str(self.beamerResolution[0]*buffer) + " "+str(self.beamerResolution[1]*buffer)
        self.textOffsetID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] / 7 * 2,
                                                    text=text,
                                                    fill="green", font="Helvetica 50")
        self.textTrapezID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] /7*3,
                                              text="Trapez: 100 010",
                                              fill="green", font="Helvetica 50")
        self.textQuadID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] / 7*4,
                                              text="Quad: 100 010",
                                              fill="green", font="Helvetica 50")
        self.textRectID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] / 7*5,
                                              text="Rect: 100 010",
                                              fill="green", font="Helvetica 50")
        self.textMouseID = self.canvas.create_text(self.beamerResolution[0] / 2, self.beamerResolution[1] / 7*6,
                                              text="Mouse: 1000 001",
                                              fill="green", font="Helvetica 50")

        self.leftFrame = tk.Frame(guiManager.mainFrame)
        self.leftFrame.pack(side="left", anchor="nw")
        self.leftTopFrame = tk.Frame(self.leftFrame)
        self.leftTopFrame.pack(side="top", anchor="nw")
        self.leftBotFrame = tk.Frame(self.leftFrame)
        self.leftBotFrame.pack(side="bottom", anchor="sw")
        self.resizeY = int(np.floor(self.beamerResolution[1] / 2))
        self.resizeX = int(np.floor(self.beamerResolution[0] / 2))
        self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize((self.resizeX, self.resizeY)))
        # self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize())
        self.panelCam = tk.Label(self.leftTopFrame, image=self.imgCam)
        self.panelCam.pack()
        self.imgMask = ImageTk.PhotoImage(Image.open('assets/mockMask.png').resize((self.resizeX, self.resizeY)))
        self.panelMask = tk.Label(self.leftBotFrame, image=self.imgMask)
        self.panelMask.pack()
        if sys.platform == "linux" or sys.platform == "linux2":
            self.guiManager.root.geometry("+{}-48".format(1280))
        guiManager.root.update()


        # print("canvas width",self.canvas.w())


    def Update(self, tick):
        # print("update gamemanager")
        # print("updating canvas")
        self.canvas.update_idletasks()
        self.canvas.update()
        self.guiManager.root.update()

        if self.guiManager._main.camFrame is not None:
            self.imgCam = Image.fromarray(self.guiManager._main.camFrameCropped)  # wo wird das bild geviertelt?
            self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
            self.imgCam = ImageTk.PhotoImage(self.imgCam)
            self.panelCam.configure(image=self.imgCam)
            self.panelCam.image = self.imgCam
        if self.guiManager._main.maskFrame is not None:
            self.imgCam = Image.fromarray(self.guiManager._main.maskFrame)
            self.imgCam = self.imgCam.resize((self.resizeX, self.resizeY))
            self.imgCam = ImageTk.PhotoImage(self.imgCam)
            self.panelMask.configure(image=self.imgCam)
            self.panelMask.image = self.imgCam
        return

    def ClickHandler(self,event):
        #self.objHandler.CheckForHit(event.x, event.y)
        #print ("button in game",event)
        text = "Mouse: " + str(event.x) + " " + str(event.y)
        self.canvas.itemconfigure(self.textMouseID, text=text)
        return

    def CheckCoords(self, coords):
        text = "Trapez: "+str(self.guiManager._main.trapezCoords[0])+ " " + str(self.guiManager._main.trapezCoords[1])
        self.canvas.itemconfigure(self.textTrapezID, text=text)
        text = "Quad: " + str(self.guiManager._main.quadCoords[0]) + " " + str(
            self.guiManager._main.quadCoords[1])
        self.canvas.itemconfigure(self.textQuadID, text=text)
        text = "Rect: " + str(self.guiManager._main.rectCoords[0]) + " " + str(
            self.guiManager._main.rectCoords[1])
        self.canvas.itemconfigure(self.textRectID, text=text)
        #print (coords)
        self.decalCurrCords = self.canvas.coords(self.decal)
        self.canvas.move(self.decal, coords[0]-self.decalCurrCords[0], coords[1]-self.decalCurrCords[1])

        #self.gameManager.CheckForHit(coords[0], coords[1])
        return

class SceneGame(Scene):
    def __init__(self,guiManager):
        super().__init__(guiManager)

        print ("Class Scene Game Selected")
        guiManager.root.bind("<Button>", self.ClickHandlerGame)
        #print("beamer res:",self.beamerResolution)

        self.canvas = tk.Canvas(self.guiManager.mainFrame, width=self.beamerResolution[0], height=self.beamerResolution[1], bd=0, highlightthickness=0)
        self.canvas.config(bg="black")
        self.canvas.pack(side="top")


        if sys.platform == "linux" or sys.platform == "linux2":
            self.guiManager.root.geometry("+{}-48".format(1400+1280-720))
        guiManager.root.update()
        #print("canvas width",self.canvas.w())
        self.gameManager = GameManager.GameManager(self)


    def ClickHandlerGame(self,event):
        #self.objHandler.CheckForHit(event.x, event.y)
        #print ("button in game",event)
        self.gameManager.CheckForHit(event.x, event.y)

    def Update(self,tick):
        #print("update gamemanager")
        self.gameManager.Update(tick)
        #print("updating canvas")
        self.canvas.update_idletasks()
        self.canvas.update()
        self.guiManager.root.update()
        return

    def CheckCoords(self,coords):
        self.gameManager.CheckForHit(coords[0],coords[1])
        return

if __name__== "__main__":
    GUITest = True
    guiManager = GUIManager(config)

    while True:
        time.sleep(0.01)
        #guiManager.canvas.update_idletasks()
        #guiManager.canvas.update()
        guiManager.Update(0.02)

        pass



