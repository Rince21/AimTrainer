import random

from pygame import mixer
import tkinter as tk
import numpy as np
from time import perf_counter
import time
from PIL import Image
from PIL import ImageTk
import datetime as dt
import pandas as pd
#import os
import socket

class GameManager:
    def __init__(self,sceneGame):
        self._sceneGame = sceneGame
        self.config = sceneGame.config
        self.canvas = sceneGame.canvas
        #self.color = 'gray9'
        #self.color = 'dark green'
        self.color = 'dark slate gray'
        #print (sceneGame.canvas.winfo_height())

        self.scene = "Select"
        self.currentGame = GameSelect(self)
        self.lastGameName = "Select"

        self.shots = 35
        self.hits = 30
        self.scoreTime = 17
        self.timeSinceLastShot = 0


    def Update(self,tick):
        self.timeSinceLastShot += tick
        self.currentGame.Update(tick)
        self.currentGame.CleanUp()
        return


    def CheckForHit(self, x, y):
        print ("GameManager Checking Hit on ",x,y)
        if self.timeSinceLastShot > 0.15:
            self.currentGame.CheckForHit(x,y)
            self.timeSinceLastShot = 0
        return

    def LoadGame(self,gameName):
        print ("Loading ",gameName)
        if gameName!= "Score":
            self.lastGameName = gameName
            self.shots=0
            self.hits=0
            self.scoreTime=0
        if gameName == "Select":
            self.canvas.delete("all")
            self.currentGame = GameSelect(self)
        elif gameName == "Targets":
            self.canvas.delete("all")
            self.scene = "Targets"
            self.currentGame = GameTargets(self)
        elif gameName == "Mozambique":
            self.canvas.delete("all")
            self.scene = "Mozambique"
            self.currentGame = GameMozambique(self)
        elif gameName == "Draw":
            self.canvas.delete("all")
            self.scene = "Draw"
            self.currentGame = GameDraw(self)
        elif gameName == "DrawHold":
            self.canvas.delete("all")
            self.scene = "DrawHold"
            self.currentGame = GameDrawHold(self)
        elif gameName == "MozambiqueHold":
            self.canvas.delete("all")
            self.scene = "MozambiqueHold"
            self.currentGame = GameMozambiqueHold(self)
        elif gameName == "Follow":
            self.canvas.delete("all")
            self.scene = "Follow"
            print("Loading2 ", gameName)
            self.currentGame = GameScore(self)
        elif gameName == "Score":
            self.canvas.delete("all")
            self.scene = "Score"
            print("Loading2 ", gameName)
            self.currentGame = GameScore(self)
        #elif gameName == "DoubleDuck":
        #    self.canvas.delete("all")
        #    self.scene = "DoubleDuck"
        #    print("Loading2 ", gameName)
        #    self.currentGame = GameDoubleDuck(self)
        elif gameName == "DuckScreen":
            self.canvas.delete("all")
            self.scene = "DuckScreen"
            print("Loading2 ", gameName)
            self.currentGame = GameDuckScreen(self)

class Game:
    def __init__(self, gameManager):
        self.gameManager = gameManager
        self.gameObjects = []
        self.gameObjectsMarked=[]
        #self.positionHistory = []


    def Update(self,tick):
        return

    def CleanUp(self):
        for obj in self.gameObjectsMarked:
            if obj in self.gameObjects:
                self.gameObjects.remove(obj)
        self.gameObjectsMarked = []

    def CheckForHit(self,x,y):
        return

class GameObject:
    def __init__(self,game):
        self.game = game
        self.targetable = False
        #self.canvasObjects = []
        #self.positionHistory = []

    def DeleteObject(self):
        try:
            self.game.gameObjectsMarked.append(self)
        except:
            print("Could not delete", self)

    def CheckForHit(self,x,y):
        return None

    def Update(self,tick):
        return



class GameSelect(Game):
    def __init__(self,gameManager):
        super().__init__(gameManager)
        #print ("Game Selection")
        self.gameObjects.append(SelectionTarget(self, text='Targets', position=[1, 1]))
        self.gameObjects.append(SelectionTarget(self, text='Draw', position=[2, 1]))
        #self.gameObjects.append(SelectionTarget(self, text='DrawHold', position=[3, 1]))
        self.gameObjects.append(SelectionTarget(self, text='Mozambique', position=[1, 2]))
        self.gameObjects.append(SelectionTarget(self, text='Score', position=[4, 3]))
        #self.gameObjects.append(SelectionTarget(self, text='MozambiqueHold', position=[2, 2]))
        self.gameObjects.append(SelectionTarget(self, text='Ducks', position=[4, 2]))
        self.gameObjects.append(SelectionTarget(self, text='DuckScreen', position=[4, 1]))
        #self.gameObjects.append(SelectionTarget(self, text='Follow',position=[1,3]))
        #self.gameObjects.append(SelectionTarget(self, text='FollowJump', position=[2, 3]))

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        #print("in GameSelect update")
        return

    def CheckForHit(self,x,y):
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            res = obj.CheckForHit(x,y)
            if res is not False:
                self.gameManager.LoadGame(res)
                return
        return

class SelectionTarget(GameObject):
    def __init__(self,game,color='green',size=150,text='',position=[0,0]):
        super().__init__(game)
        self.color = self.game.gameManager.color
        self.game = game
        self.canvas = game.gameManager.canvas
        self.targetable = True
        self.text = text

        self.timer = 0
        self.canvasObjects = []
        self.size = size

        self.idOval = self.canvas.create_oval(0, 0, self.size*1.5, self.size, fill=self.color)
        self.canvasObjects.append(self.idOval)

        if self.text != '':
            self.idText = self.canvas.create_text(int(self.size*1.5/2),int(self.size/2),text=text,font=("Arial",30))
            self.canvasObjects.append(self.idText)

        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()

        # Startposition
        if position != '':
            #print(position[0])
            posNew = [int(self.canvas_width*(0.1+(position[0]-1)*0.2)),int(self.canvas_height*(0.125+(position[1]-1)*0.25))]
            for obj in self.canvasObjects:
                posCurr = self.canvas.coords(obj)
                self.canvas.move(obj,posNew[0],posNew[1])


        #if method == 'duck':
        #    self.InitWaitForDuck()
        ####    #self.RandomizeDuckPos()
        #else:
        #    self.RandomizePosV()
        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1


    def Update(self, tick):
        self.timer += tick
        #print (self.timer)
        return


    def CheckForHit(self,x,y):
        if self.timer > 2:
            pos = self.canvas.coords(self.idOval)
            radius = (pos[2]-pos[0])/2
            mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
            diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
            if diff <= radius:
                return self.text
        return False


class GameScore(Game):
    def __init__(self,gameManager):
        print("Start Init")
        super().__init__(gameManager)
        self.game = gameManager.lastGameName
        self.scoretime = gameManager.scoreTime
        self.shots = gameManager.shots
        self.hits = gameManager.hits
        print("Loading Scene Score")
        self.canvas = gameManager.canvas
        print ("Loading Scene Score")

        # Calculate Score
        if self.shots > 0:
            self.hitperc = self.hits/self.shots
        else:
            self.hitperc = 0
        if self.scoretime > 0:
            self.score = self.scoretime/self.hitperc
        else:
            self.score = self.hits*self.hitperc
        self.score = f"{self.score:.2f}"
        self.hitperc = f"{self.hitperc:.2f}"

        # Write Score to Log
        scoreBIN = "./score.csv"
        string = "\n"+str(socket.gethostname()
)+";"+ str(self.game) + ";" + dt.datetime.now().strftime("%Y%m%d%H%M") + ";" + self.score + ";" + self.hitperc + ";" + str(self.hits) + ";" + str(self.shots) + ";" + str(self.scoretime)
        with open(scoreBIN, "a", encoding='utf-8', errors='ignore') as file:
            file.write(string)

        # Read Highscore from Log

        table = pd.read_csv(scoreBIN, sep=";")
        table = table.loc[table["host"] == socket.gethostname()]
        table = table.loc[table["game"]==self.game]
        hs = table.loc[table["score"] == table["score"].max()].head(n=1)
        # print (highScore)
        print(hs["score"].iloc[0], hs["hits"].iloc[0])

        #               New         # Best
        #   Score       123         #Score
        #   hitperc       132      #hitperc
        #   hits         123       # hits
        #   shots         123      #shots
        #   time         123       # time
                                 # return
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        self.canvas.create_text(width / 4*2,height/9*2, text = "New", fill = self.gameManager.color, font = "Helvetica 30")
        self.canvas.create_text(width / 4*3,height/9*2, text = "Best", fill = self.gameManager.color, font = "Helvetica 30")

        self.canvas.create_text(width / 4*1,height/9*3, text = "Score", fill = self.gameManager.color, font = "Helvetica 30")
        self.canvas.create_text(width / 4*2,height/9*3, text = self.score, fill = self.gameManager.color, font = "Helvetica 30")
        self.canvas.create_text(width / 4 * 3, height / 9 * 3, text=hs["score"].iloc[0], fill=self.gameManager.color,
                                font="Helvetica 30")

        self.canvas.create_text(width / 4 * 1, height / 9 * 4, text="Quota", fill=self.gameManager.color,
                                font="Helvetica 30")
        self.canvas.create_text(width / 4 * 2, height / 9 * 4, text=self.hitperc, fill=self.gameManager.color,
                                font="Helvetica 30")
        self.canvas.create_text(width / 4 * 3, height / 9 * 4, text=hs["hitperc"].iloc[0], fill=self.gameManager.color,
                                font="Helvetica 30")

        self.canvas.create_text(width / 4 * 1, height / 9 * 5, text="Hits", fill=self.gameManager.color,
                                font="Helvetica 30")
        self.canvas.create_text(width / 4 * 2, height / 9 * 5, text=self.hits, fill=self.gameManager.color,
                                font="Helvetica 30")
        self.canvas.create_text(width / 4 * 3, height / 9 * 5, text=hs["hits"].iloc[0], fill=self.gameManager.color,
                                font="Helvetica 30")

        self.canvas.create_text(width / 4 * 1, height / 9 * 6, text="Shots", fill=self.gameManager.color,
                                font="Helvetica 30")
        self.canvas.create_text(width / 4 * 2, height / 9 * 6, text=self.shots, fill=self.gameManager.color,
                                font="Helvetica 30")
        self.canvas.create_text(width / 4 * 3, height / 9 * 6, text=hs["shots"].iloc[0], fill=self.gameManager.color,
                                font="Helvetica 30")

        if self.scoretime > 0:
            self.canvas.create_text(width / 4 * 1, height / 9 * 7, text="Time", fill=self.gameManager.color,
                                    font="Helvetica 30")
            self.canvas.create_text(width / 4 * 2, height / 9 * 7, text=self.scoretime, fill=self.gameManager.color,
                                    font="Helvetica 30")
            self.canvas.create_text(width / 4 * 3, height / 9 * 7, text=hs["time"].iloc[0], fill=self.gameManager.color,
                                    font="Helvetica 30")


        #self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height() / 7 * 2,
        #                                            text="Time: "+str(round(self.time,2)),
        #                                            fill=self.gameManager.color, font="Helvetica 50")
        #self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height() / 7 * 3,
        #                        text="Shots: " + str(self.shots),
        #                        fill=self.gameManager.color, font="Helvetica 50")
        #self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height() / 7 * 4,
        #                        text="Hits: " + str(self.hits),
        #                        fill=self.gameManager.color, font="Helvetica 50")
        #if self.scoretime is not None:
        #    self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height() / 7 * 5,
        #                            text="ScoreTime: " + str(round(self.scoretime,2)),
        #                            fill=self.gameManager.color, font="Helvetica 50")
#
#
        self.gameObjects.append(SelectionTarget(self, text='Select', position=[4, 2]))
        #print ("Built Scene Score")
        return

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        return

    def CheckForHit(self,x,y):
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                res = obj.CheckForHit(x, y)
                if res is not False:
                    self.gameManager.LoadGame(res)
                    return
        return


class GameTargets(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.counter = Counter(self,[self.gameManager.canvas.winfo_width()*0.5,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.counter)
        self.timer = Timer(self,[self.gameManager.canvas.winfo_width()*0.8,self.gameManager.canvas.winfo_height()*0.1],'up')
        self.gameObjects.append(self.timer)
        self.targetSize=int(self.gameManager.config["game"]["targetSize"])
        self.targetSpeed=int(self.gameManager.config["game"]["targetSpeed"])
        self.gameObjects.append(MovingTarget(self,size=self.targetSize,speed=self.targetSpeed))
        self.gameObjects.append(MovingTarget(self,size=self.targetSize,speed=self.targetSpeed))
        self.shots = 0
        self.gameTime= int(self.gameManager.config["game"]["targetTime"])

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        if self.timer.current > self.gameTime:
            self.gameManager.shots = self.shots
            self.gameManager.hits = self.counter.hits
            self.gameManager.scoreTime = 0
            self.gameManager.LoadGame('Score')
        return

    def CheckForHit(self,x,y):
        self.shots +=1
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                if obj.CheckForHit(x,y):
                    self.counter.hits +=1
                    obj.RandomizePosV()
        return

class MovingTarget(GameObject):
    def __init__(self,game,color='green',size=80,speed=60,moveType='linear'):
        super().__init__(game)

        self.color = self.game.gameManager.color
        self.game = game
        self.targetable = True
        self.canvas = game.gameManager.canvas
        self.speed = speed
        self.moveType = moveType
        self.size = size
        self.areaRed = self.game.gameManager.config["calibration"]["areaReduction"]

        self.id = self.canvas.create_oval(0, 0, self.size, self.size, fill=self.color)
        #self.game.canvasObjects.append(self.id)

        self.RandomizePosV()

    def RandomizePosV(self):
        posCurr = self.canvas.coords(self.id)
        posNew = np.random.rand(2)
        posNew = (self.canvas.winfo_width() * (0.2 + posNew[0] * 0.6), self.canvas.winfo_height() * (0.2 + posNew[1] * 0.6))
        self.canvas.move(self.id, posNew[0]-posCurr[0],posNew[1]-posCurr[1])
        v = np.random.rand(2)
        v[0] -= 0.5
        v[1] -= 0.5
        v = v / np.linalg.norm(v) * self.speed
        self.vx = v[0]
        self.vy = v[1]

    def Update(self,tick):
        self.LinearMovement(tick)
        #self.BounceMovement(tick)
        return

    def BounceMovement(self, timeFactor):
        pos = self.canvas.coords(self.id)
        if pos[1] <= 0:  # or pos[3] > self.canvas_height:
            self.vy = self.vy * -1
            self.canvas.move(self.id, 0, -1 * pos[1])
        if pos[3] > self.canvas_height:
            self.vy = self.vy * -1
            self.canvas.move(self.id, 0, -1 * pos[3] + self.canvas_height)
        if pos[0] <= 0:
            self.vx = self.vx * -1
            self.canvas.move(self.id, -1 * pos[0], 0)
        if pos[2] > self.canvas_width:
            self.vx = self.vx * -1
            self.canvas.move(self.id, -1 * pos[2] + self.canvas_width, 0)
        self.vy += timeFactor * 1000

        self.canvas.move(self.id, self.vx * timeFactor, self.vy * timeFactor)
        return

    def LinearMovement(self, tick):
        pos = self.canvas.coords(self.id)
        if pos[1] <= self.canvas.winfo_height() *self.areaRed: #or pos[3] > self.canvas_height:
            self.vy = self.vy * -1
            self.canvas.move(self.id, 0, -pos[1]+self.canvas.winfo_height() * self.areaRed)
        if pos[3] > self.canvas.winfo_height()*(1- self.areaRed):
            self.vy = self.vy * -1
            self.canvas.move(self.id, 0, -pos[3]+self.canvas.winfo_height()*(1- self.areaRed))
        if pos[0] <= self.canvas.winfo_width()* self.areaRed:
            self.vx = self.vx * -1
            self.canvas.move(self.id, -pos[0]+self.canvas.winfo_width() * self.areaRed,0)
        if pos[2] > self.canvas.winfo_width()*(1- self.areaRed):
            self.vx = self.vx * -1
            self.canvas.move(self.id, -pos[2]+self.canvas.winfo_width()*(1- self.areaRed),0)
        #if pos[1] <= 0: #or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #    self.canvas.move(self.id, 0, -pos[1])
        #if pos[3] > self.canvas.winfo_height():
        #    self.vy = self.vy * -1
        #    self.canvas.move(self.id, 0, -pos[3]+self.canvas.winfo_height())
        #if pos[0] <= 0:
        #    self.vx = self.vx * -1
        #    self.canvas.move(self.id, -pos[0],0)
        #if pos[2] > self.canvas.winfo_width():
        #    self.vx = self.vx * -1
        #    self.canvas.move(self.id, -pos[2]+self.canvas.winfo_width(),0)
        self.canvas.move(self.id, self.vx * tick, self.vy * tick)
        return

    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2] - pos[0]) / 2
        mid = [(pos[2] + pos[0]) / 2, (pos[3] + pos[1]) / 2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            return True
        return False



class GameMozambique(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.counter = Counter(self,[self.gameManager.canvas.winfo_width()*0.5,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.counter)
        self.timer = Timer(self,[self.gameManager.canvas.winfo_width()*0.8,self.gameManager.canvas.winfo_height()*0.1],'up')
        self.gameObjects.append(self.timer)
        self.scoreTimer = ScoreTime(self, [self.gameManager.canvas.winfo_width() * 0.2,
                                           self.gameManager.canvas.winfo_height() * 0.1])
        self.gameObjects.append(self.scoreTimer)
        self.gameObjects.append(QuickDrawMozambique(self,self.gameManager.canvas,self.gameManager.config))
        self.shots = 0

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        return

    def CheckForHit(self,x,y):
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                obj.CheckForHit(x,y)

        return

class QuickDrawMozambique(GameObject):  # 10 targets
    def __init__(self,game,canvas,config,color='green'):

        super().__init__(game)
        self.targetable = True
        self.config = config
        self.canvas = canvas
        self.canvasObjects = []
        self.game = game

        self.size =self.config["game"]["mozSize1"]

        self.color = self.game.gameManager.color
        self.id = canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.canvasObjects.append(self.id)

        self.hideTime = 0
        self.currentTimer = 0
        self.hideBoole = True
        self.currentShots = 0 # Zwei Schuss, dann gezielt auf kleines Ziel
        self.currentTargetNumber = 0

        self.hpStart = 3
        self.hpCurrent = 3
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()

        self.HideTarget()

        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1

    def HideTarget(self):
        self.hpCurrent = self.hpStart
        self.currentShots = 0
        self.hideBoole = True
        self.hideTime = 3 + 2*np.random.random()
        #self.game.counter.hits = round(self.game.counter.hits + self.currentTimer,2)
        self.currentTimer = 0
        #posCurr = self.canvas.coords(self.id)
        #posNew = [-200,-200]
        self.canvas.coords(self.id, -200,-200,self.size-200,self.size-200)
        return

    def WaitForActive(self,tick):
        self.currentTimer +=tick
        if self.currentTimer > self.hideTime:
            self.hideBoole = False
            posCurr = self.canvas.coords(self.id)
            posNew = np.random.rand(2)
            posNew = (
            self.canvas.winfo_width() * (0.2 + posNew[0] * 0.6), self.canvas.winfo_height() * (0.2 + posNew[1] * 0.5))
            self.canvas.move(self.id, posNew[0] - posCurr[0], posNew[1] - posCurr[1])
            self.currentTimer =0


    def WaitForHit(self,tick):
        self.currentTimer +=tick

    def Update(self, tick):
        if self.hideBoole:
            self.WaitForActive(tick)
        else:
            self.WaitForHit(tick)
        return


    def CheckForHit(self,x,y):
        if self.hideBoole:
            return
        self.game.shots +=1
        self.currentShots +=1

        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)

        if diff <= radius:
            self.hpCurrent -= 1
            self.game.counter.hits += 1

            if self.hpCurrent <= 0:
                self.game.scoreTimer.scoreTime += self.currentTimer
                self.currentTargetNumber+=1
                if self.currentTargetNumber == 10:
                    self.game.gameManager.shots = self.game.shots
                    self.game.gameManager.hits = self.game.counter.hits
                    self.game.gameManager.time = self.game.timer.current
                    self.game.gameManager.scoreTime = self.game.scoreTimer.scoreTime
                    self.game.gameManager.LoadGame('Score')
                self.HideTarget()
                # posNew = np.random.rand(2) #random movement


        if self.currentShots == 2:
            radius = self.config["game"]["mozSize3"] / 2
            mid[1] = mid[1] - self.config["game"]["mozMove3"]
            self.canvas.coords(self.id, mid[0] - radius, mid[1] - radius, mid[0] + radius, mid[
                1] + radius)  # shrink and move (x1, y1, x2, y2, ), with (x1,y1) the coordinates of the top left corner and (x2, y2) those of the bottom right corner.
            self.hpCurrent =1


        return


class GameDraw(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.time = 0
        self.shots = 0
        self.counter = Counter(self,[self.gameManager.canvas.winfo_width()*0.5,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.counter)
        self.timer = Timer(self,[self.gameManager.canvas.winfo_width()*0.8,self.gameManager.canvas.winfo_height()*0.1],'up')
        self.scoreTimer = ScoreTime(self,[self.gameManager.canvas.winfo_width()*0.2,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.timer)
        self.gameObjects.append(self.scoreTimer)
        self.gameObjects.append(QuickDrawTarget(self,self.gameManager.canvas,self.gameManager.config))



    def Update(self,tick):
        self.time += tick
        for obj in self.gameObjects:
            obj.Update(tick)
        return

    def CheckForHit(self,x,y):
        self.shots += 1
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                obj.CheckForHit(x,y)
        return

class QuickDrawTarget(GameObject):
    def __init__(self,game,canvas,config,color='green'):
        super().__init__(game)
        self.color = self.game.gameManager.color
        self.targetable = True
        self.config = config
        self.canvas = canvas
        self.canvasObjects = []
        self.game = game
        self.positionHistory = []

        self.size = 80
        self.id = canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.canvasObjects.append(self.id)

        self.hideTime = 0
        self.currentTimer = 0
        self.hideBoole = True

        self.hpStart = 1
        self.hpCurrent = 1
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()

        self.HideTarget()

        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1

    def HideTarget(self):
        self.hpCurrent = self.hpStart
        self.shotsOnTarget = 0

        self.hideBoole = True
        self.hideTime = 3 + 2 * np.random.random()

        self.currentTimer = 0
        # posCurr = self.canvas.coords(self.id)
        # posNew = [-200,-200]
        self.canvas.move(self.id, -3000,-3000)
        return


    def WaitForActive(self,tick):
        self.currentTimer +=tick
        if self.currentTimer > self.hideTime:
            self.hideBoole = False
            posCurr = self.canvas.coords(self.id)
            posNew = np.random.rand(2)
            posNew = (
            self.canvas.winfo_width() * (0.2 + posNew[0] * 0.6), self.canvas.winfo_height() * (0.2 + posNew[1] * 0.6))
            self.canvas.move(self.id, posNew[0] - posCurr[0], posNew[1] - posCurr[1])
            self.currentTimer =0


    def WaitForHit(self,tick):
        self.currentTimer +=tick

    def Update(self, tick):
        if self.hideBoole:
            self.WaitForActive(tick)
        else:
            self.WaitForHit(tick)
        return


    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.game.counter.hits +=1
            self.game.scoreTimer.scoreTime = round(self.game.scoreTimer.scoreTime + self.currentTimer, 2)
            if self.game.counter.hits >= 10:
                self.game.gameManager.shots = self.game.shots
                self.game.gameManager.hits = self.game.counter.hits
                self.game.gameManager.time = self.game.time
                self.game.gameManager.scoreTime = self.game.scoreTimer.scoreTime
                self.game.gameManager.LoadGame('Score')
            self.HideTarget()
            return True
        return False



class GameDrawHold(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.time = 0
        self.shots = 0
        self.counter = Counter(self,[self.gameManager.canvas.winfo_width()*0.5,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.counter)
        self.timer = Timer(self,[self.gameManager.canvas.winfo_width()*0.8,self.gameManager.canvas.winfo_height()*0.1],'up')
        self.scoreTimer = ScoreTime(self,[self.gameManager.canvas.winfo_width()*0.2,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.timer)
        self.gameObjects.append(self.scoreTimer)
        self.OKButton = OKButton(self)
        self.gameObjects.append(self.OKButton)
        self.target = TargetDrawHold(self,self.gameManager.canvas,self.gameManager.config)
        self.gameObjects.append(self.target)

        self.OKButton.ShowOKButton()
        self.target.Deactivate()
        self.target.HideTarget()



    def Update(self,tick):
        self.time += tick
        for obj in self.gameObjects:
            obj.Update(tick)
        return

    def CheckForHit(self,x,y):
        self.shots += 1
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                obj.CheckForHit(x,y)
        return

    def SetTargetToWait(self):
        self.target.Activate()

    def ActivateOKButton(self):
        self.OKButton.ShowOKButton()

class TargetDrawHold(GameObject):
    def __init__(self,game,canvas,config,color='green'):
        super().__init__(game)
        self.color = self.game.gameManager.color
        self.targetable = True
        self.config = config
        self.canvas = canvas
        self.canvasObjects = []
        self.game = game
        self.positionHistory = []

        self.size = 40
        self.id = canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.canvasObjects.append(self.id)

        self.hideTime = 0
        self.currentTimer = 0
        self.hideBoole = True

        self.active = False

        self.hpStart = 1
        self.hpCurrent = 1
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()

        self.HideTarget()

        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1

    def HideTarget(self):
        self.hpCurrent = self.hpStart
        self.shotsOnTarget = 0

        self.hideBoole = True
        self.hideTime = 3 + 2 * np.random.random()

        self.currentTimer = 0
        # posCurr = self.canvas.coords(self.id)
        # posNew = [-200,-200]
        self.canvas.move(self.id, -3000,-3000)
        return


    def WaitForActive(self,tick):
        self.currentTimer +=tick
        if self.currentTimer > self.hideTime:
            self.hideBoole = False
            posCurr = self.canvas.coords(self.id)
            posNew = np.random.rand(2)
            posNew = (
            self.canvas.winfo_width() * (0.2 + posNew[0] * 0.6), self.canvas.winfo_height() * (0.2 + posNew[1] * 0.6))
            self.canvas.move(self.id, posNew[0] - posCurr[0], posNew[1] - posCurr[1])
            self.currentTimer =0

    def Deactivate(self):
        self.active = False
        self.game.ActivateOKButton()

    def Activate(self):
        self.active = True

    def WaitForHit(self,tick):
        self.currentTimer +=tick

    def Update(self, tick):
        if self.active:
            if self.hideBoole:
                self.WaitForActive(tick)
            else:
                self.WaitForHit(tick)
        return


    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.game.counter.hits +=1
            self.game.scoreTimer.scoreTime = round(self.game.scoreTimer.scoreTime + self.currentTimer, 2)
            if self.game.counter.hits >= 10:
                self.game.gameManager.shots = self.game.shots
                self.game.gameManager.hits = self.game.counter.hits
                self.game.gameManager.time = self.game.time
                self.game.gameManager.scoreTime = self.game.scoreTimer.scoreTime
                self.game.gameManager.LoadGame('Score')
            else:
                self.HideTarget()
                self.Deactivate()
            return True
        return False


class OKButton(GameObject):
    def __init__(self,game):
        super().__init__(game)
        self.game = game
        self.color = self.game.gameManager.color
        self.targetable = True
        self.canvas = self.game.gameManager.canvas
        self.canvasObjects = []


        self.size = 80
        self.id = self.canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.idtext = self.canvas.create_text(self.size/2, self.size/2, text="OK", font=("Arial", 40), fill = "black")
        self.canvasObjects.append(self.id)

        self.hideBoole = True

        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()



        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1

    def HideOKButton(self):
        # posCurr = self.canvas.coords(self.id)
        # posNew = [-200,-200]
        self.canvas.move(self.id, -3000,-3000)
        self.canvas.move(self.idtext,-3000,-3000)
        return

    def ShowOKButton(self):
        posCurr = self.canvas.coords(self.id)
        posNew = (
            self.canvas.winfo_width() /2, self.canvas.winfo_height() /2)
        self.canvas.move(self.id, posNew[0] - posCurr[0], posNew[1] - posCurr[1])
        self.canvas.move(self.idtext, posNew[0] - posCurr[0], posNew[1] - posCurr[1])
        return


    def Update(self, tick):
        return


    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.game.SetTargetToWait()
            self.HideOKButton()
        return False


class GameMozambiqueHold(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.counter = Counter(self,[self.gameManager.canvas.winfo_width()*0.5,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.counter)
        self.timer = Timer(self,[self.gameManager.canvas.winfo_width()*0.8,self.gameManager.canvas.winfo_height()*0.1],'up')
        self.gameObjects.append(self.timer)
        self.scoreTimer = ScoreTime(self, [self.gameManager.canvas.winfo_width() * 0.2,
                                           self.gameManager.canvas.winfo_height() * 0.1])
        self.gameObjects.append(self.scoreTimer)
        self.shots = 0

        self.OKButton = OKButton(self)
        self.gameObjects.append(self.OKButton)
        self.target = QuickDrawMozambiqueHold(self, self.gameManager.canvas, self.gameManager.config)
        self.gameObjects.append(self.target)

        self.OKButton.ShowOKButton()
        self.target.Deactivate()
        self.target.HideTarget()

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        return

    def CheckForHit(self,x,y):
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                obj.CheckForHit(x,y)
        return

    def SetTargetToWait(self):
        self.target.Activate()

    def ActivateOKButton(self):
        self.OKButton.ShowOKButton()

class GameFollow(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.counter = Counter(self,[self.gameManager.canvas.winfo_width()*0.5,self.gameManager.canvas.winfo_height()*0.1])
        self.gameObjects.append(self.counter)
        self.timer = Timer(self,[self.gameManager.canvas.winfo_width()*0.8,self.gameManager.canvas.winfo_height()*0.1],'up')
        self.gameObjects.append(self.timer)
        self.gameObjects.append(FollowTarget(self))
        self.shots = 0

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        if self.timer.current > 60:
            self.gameManager.shots = self.shots
            self.gameManager.hits = self.counter.hits
            self.gameManager.scoreTime = 0
            self.gameManager.LoadGame('Score')
        return

    def CheckForHit(self,x,y):
        self.shots +=1
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                if obj.CheckForHit(x,y):
                    self.counter.hits +=1
                    obj.RandomizePosV()
        return

class FollowTarget(GameObject):
    def __init__(self,game,color='green',size=80,maxspeed=60,accel=1):
        super().__init__(game)

        self.color = self.game.gameManager.color
        self.game = game
        self.targetable = True
        self.canvas = game.gameManager.canvas
        self.speed = speed
        self.moveType = moveType
        self.size = size
        self.areaRed = self.game.gameManager.config["calibration"]["areaReduction"]

        self.maxSpeed=maxspeed
        self.accelMaxTime = 2
        self.accelMinTime= 1
        self.maxaccel = accel
        self.id = self.canvas.create_oval(0, 0, self.size, self.size, fill=self.color)
        #self.game.canvasObjects.append(self.id)

        self.RandomizePosV()

    def RandomizePosV(self):
        posCurr = self.canvas.coords(self.id)
        posNew = np.random.rand(2)
        posNew = (self.canvas.winfo_width() * (0.2 + posNew[0] * 0.6), self.canvas.winfo_height() * (0.2 + posNew[1] * 0.6))
        self.canvas.move(self.id, posNew[0]-posCurr[0],posNew[1]-posCurr[1])
        v = np.random.rand(2)
        v[0] -= 0.5
        v[1] -= 0.5
        v = v / np.linalg.norm(v) * self.speed
        self.vx = v[0]
        self.vy = v[1]

    def Update(self,tick):
        self.Movement(tick)
        self.UpdateAcceleration(tick)
        #self.BounceMovement(tick)
        return

    def UpdateAcceleration(self,tick):
        self.currentAccelTime += tick
        if self.currentAccelTime >= self.accelTargetTime:
            self.CreateNewAcceleration()

    def CreateNewAcceleration(self):
        self.currentAccelTime = 0
        self.accelTargetTime = random.Random()*(self.accelMaxTime-self.accelMinTime)+self.accelMinTime
        randx = random.Random()
        randy = random.Random()
        together = randx+randy
        randx = randx / together
        randy = randy / together
        self.accelx = randx * self.maxaccel
        self.accely = randy * self.maxaccel

    def Movement(self, tick):
        pos = self.canvas.coords(self.id)
        if pos[1] <= self.canvas.winfo_height() *self.areaRed: #or pos[3] > self.canvas_height:
            self.vy = self.vy * -1
            self.canvas.move(self.id, 0, -pos[1]+self.canvas.winfo_height() * self.areaRed)
        if pos[3] > self.canvas.winfo_height()*(1- self.areaRed):
            self.vy = self.vy * -1
            self.canvas.move(self.id, 0, -pos[3]+self.canvas.winfo_height()*(1- self.areaRed))
        if pos[0] <= self.canvas.winfo_width()* self.areaRed:
            self.vx = self.vx * -1
            self.canvas.move(self.id, -pos[0]+self.canvas.winfo_width() * self.areaRed,0)
        if pos[2] > self.canvas.winfo_width()*(1- self.areaRed):
            self.vx = self.vx * -1
            self.canvas.move(self.id, -pos[2]+self.canvas.winfo_width()*(1- self.areaRed),0)

        self.vx += self.accelx*tick/1000
        self.vy += self.accely * tick/1000
        self.canvas.move(self.id, self.vx * tick, self.vy * tick)
        return

    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2] - pos[0]) / 2
        mid = [(pos[2] + pos[0]) / 2, (pos[3] + pos[1]) / 2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            return True
        return False


class QuickDrawMozambiqueHold(GameObject):  # 10 targets
    def __init__(self,game,canvas,config,color='green'):

        super().__init__(game)
        self.targetable = True
        self.config = config
        self.canvas = canvas
        self.canvasObjects = []
        self.game = game

        self.size =self.config["game"]["mozSize1"]

        self.color = self.game.gameManager.color
        self.id = canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.canvasObjects.append(self.id)

        self.hideTime = 0
        self.currentTimer = 0
        self.hideBoole = True
        self.currentShots = 0 # Zwei Schuss, dann gezielt auf kleines Ziel
        self.currentTargetNumber = 0

        self.hpStart = 3
        self.hpCurrent = 3
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()



        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1

    def Deactivate(self):
        self.active = False
        self.HideTarget()
        self.game.ActivateOKButton()

    def Activate(self):
        self.active = True

    def HideTarget(self):
        self.hpCurrent = self.hpStart
        self.currentShots = 0
        self.hideBoole = True
        self.hideTime = 3 + 2*np.random.random()
        #self.game.counter.hits = round(self.game.counter.hits + self.currentTimer,2)
        self.currentTimer = 0
        #posCurr = self.canvas.coords(self.id)
        #posNew = [-200,-200]
        self.canvas.coords(self.id, -200,-200,self.size-200,self.size-200)
        return

    def WaitForActive(self,tick):
        self.currentTimer +=tick
        if self.currentTimer > self.hideTime:
            self.hideBoole = False
            posCurr = self.canvas.coords(self.id)
            posNew = np.random.rand(2)
            posNew = (
            self.canvas.winfo_width() * (0.2 + posNew[0] * 0.6), self.canvas.winfo_height() * (0.2 + posNew[1] * 0.5))
            self.canvas.move(self.id, posNew[0] - posCurr[0], posNew[1] - posCurr[1])
            self.currentTimer =0


    def WaitForHit(self,tick):
        self.currentTimer +=tick

    def Update(self, tick):
        if self.active:
            if self.hideBoole:
                self.WaitForActive(tick)
            else:
                self.WaitForHit(tick)
        return


    def CheckForHit(self,x,y):
        if self.hideBoole:
            return
        self.game.shots +=1
        self.currentShots +=1

        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)

        if diff <= radius:
            self.hpCurrent -= 1
            self.game.counter.hits += 1

            if self.hpCurrent <= 0:
                self.game.scoreTimer.scoreTime += self.currentTimer
                self.currentTargetNumber+=1
                if self.currentTargetNumber == 3:
                    self.game.gameManager.shots = self.game.shots
                    self.game.gameManager.hits = self.game.counter.hits
                    self.game.gameManager.time = self.game.timer.current
                    self.game.gameManager.scoreTime = self.game.scoreTimer.scoreTime
                    self.game.gameManager.LoadGame('Score')
                else:
                    self.Deactivate()

                    self.game.ActivateOKButton()
                # posNew = np.random.rand(2) #random movement


        if self.currentShots == 2:
            radius = self.config["game"]["mozSize3"] / 2
            mid[1] = mid[1] - self.config["game"]["mozMove3"]
            self.canvas.coords(self.id, mid[0] - radius, mid[1] - radius, mid[0] + radius, mid[
                1] + radius)  # shrink and move (x1, y1, x2, y2, ), with (x1,y1) the coordinates of the top left corner and (x2, y2) those of the bottom right corner.
            self.hpCurrent =1


        return


class GameDuckScreen(Game):
    def __init__(self, gameManager):
        super().__init__(gameManager)
        self.gameObjects.append(DuckScreenTarget(self,self.gameManager.canvas,self.gameManager.config))
        self.gameObjects.append(EndButton(self))

    def Update(self,tick):
        for obj in self.gameObjects:
            obj.Update(tick)
        return

    def CheckForHit(self,x,y):
        self.gameObjects.append(Decal(self,[x,y]))
        for obj in self.gameObjects:
            if obj.targetable:
                obj.CheckForHit(x,y)
        return

class DuckScreenTarget(GameObject):
    def __init__(self,game,canvas,config,size=60,livetime=2.1):
        super().__init__(game)
        self.color = self.game.gameManager.color
        self.targetable = False
        self.config = config
        self.canvas = canvas
        self.canvasObjects = []
        self.game = game
        self.positionHistory = []
        self.livetime = livetime

        self.size = size
        self.id = canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.canvasObjects.append(self.id)

        self.hideTime = 0
        self.currentTimer = 0
        self.hideBoole = True

        self.hpStart = 1
        self.hpCurrent = 1
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()

        self.HideTarget()

        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1

    def HideTarget(self):
        self.hpCurrent = self.hpStart
        self.shotsOnTarget = 0

        self.hideBoole = True
        self.hideTime = 4 + 2.5 * np.random.random()

        self.currentTimer = 0
        # posCurr = self.canvas.coords(self.id)
        # posNew = [-200,-200]
        self.canvas.move(self.id, -3000,-3000)
        return


    def WaitForActive(self,tick):
        self.currentTimer +=tick
        if self.currentTimer > self.hideTime:
            self.hideBoole = False
            self.startHeight = self.canvas.winfo_height()*(0.1 + np.random.rand(1)[0]*0.8)
            self.targetHeight = self.canvas.winfo_height()*(0.1 + np.random.rand(1)[0]*0.8)
            if np.random.rand(1)[0]<0.5:
                self.posStart = (self.canvas.winfo_width()*0.05,self.startHeight)
                self.posTarget = (self.canvas.winfo_width()*0.9,self.targetHeight)
            else:
                self.posStart = (
                self.canvas.winfo_width() * 0.9, self.startHeight)
                self.posTarget = (
                self.canvas.winfo_width() * 0.05, self.targetHeight)

            posCurr = self.canvas.coords(self.id)
            print (self.posTarget,self.posStart)
            self.canvas.move(self.id, self.posStart[0] - posCurr[0], self.posStart[1] - posCurr[1])
            self.currentTimer =0


    def WaitForHit(self,tick):
        self.currentTimer +=tick
        if self.currentTimer>= self.livetime:
            self.HideTarget()
            return
        newPosX = self.currentTimer/self.livetime * (self.posTarget[0]-self.posStart[0])+self.posStart[0]
        newPosY= self.currentTimer/self.livetime * (self.posTarget[1]-self.posStart[1])+self.posStart[1]
        posCurr = self.canvas.coords(self.id)
        print (self.currentTimer,newPosX,newPosY)
        self.canvas.move(self.id, newPosX - posCurr[0], newPosY - posCurr[1])
        return

    def Update(self, tick):
        if self.hideBoole:
            self.WaitForActive(tick)
        else:
            self.WaitForHit(tick)
        return


    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.game.counter.hits +=1
            self.game.scoreTimer.scoreTime = round(self.game.scoreTimer.scoreTime + self.currentTimer, 2)
            if self.game.counter.hits >= 10:
                self.game.gameManager.shots = self.game.shots
                self.game.gameManager.hits = self.game.counter.hits
                self.game.gameManager.time = self.game.time
                self.game.gameManager.scoreTime = self.game.scoreTimer.scoreTime
                self.game.gameManager.LoadGame('Score')
            self.HideTarget()
            return True
        return False

class EndButton(GameObject):
    def __init__(self,game):
        super().__init__(game)
        self.game = game
        #self.color = self.game.gameManager.color
        self.color = 'black'
        self.targetable = True
        self.canvas = self.game.gameManager.canvas
        self.canvasObjects = []


        self.size = 60
        self.id = self.canvas.create_oval(0,0,self.size,self.size, fill=self.color)
        self.canvasObjects.append(self.id)

        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width =  self.canvas.winfo_width()

        posCurr = self.canvas.coords(self.id)
        posNew = (
            self.canvas.winfo_width() *7/ 8, self.canvas.winfo_height() *5/ 6)
        self.canvas.move(self.id, posNew[0] - posCurr[0], posNew[1] - posCurr[1])

        #if pos[1] <= 0 or pos[3] > self.canvas_height:
        #    self.vy = self.vy * -1
        #if pos[0] <= 0 or pos[2] >= self.canvas_width:
        #    self.vx = self.vx * -1
        return


    def CheckForHit(self,x,y):
        pos = self.canvas.coords(self.id)
        radius = (pos[2]-pos[0])/2
        mid = [(pos[2]+pos[0])/2,(pos[3]+pos[1])/2]
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.game.gameManager.LoadGame('Select')
        return False

class Decal(GameObject):
    def __init__(self,game,pos):
        super().__init__(game)
        self.game = game
        self.canvas = game.gameManager.canvas
        self.lifeTime = 0
        self.id = self.canvas.create_oval(-3, -3, 3, 3, fill='red4')
        self.canvas.move(self.id, pos[0],pos[1])

    def Update(self,tick):
        #print ("updating decal",self.lifeTime)
        self.lifeTime += tick
        if self.lifeTime > 2:
            self.canvas.delete(self.id)
            self.DeleteObject()

class Counter(GameObject):
    def __init__(self,game,pos):
        super().__init__(game)
        self.game = game
        self.pos = pos
        self.canvas = game.gameManager.canvas
        self.hits = 0
        self.id = self.canvas.create_text(self.pos[0], self.pos[1], text=self.hits, font=("Arial", 60), fill=self.game.gameManager.color)

    def Update(self,tick):
            self.canvas.itemconfig(self.id, text=self.hits)

    def CheckForHit(self,x,y):
        return False

class Timer(GameObject):
    def __init__(self, game, pos,direction):
        super().__init__(game)
        self.canvas = self.game.gameManager.canvas
        self.current = 0
        self.direction = direction
        self.pos = pos
        if direction == 'up':
            self.id = self.canvas.create_text(pos[0], pos[1], text=int(np.floor(self.current)),
                                                font=("Arial", 60), fill=self.game.gameManager.color)
        else:
            self.id = self.canvas.create_text(pos[0], pos[1], text=int(np.ceil(self.current)),
                                              font=("Arial", 60), fill=self.game.gameManager.color)

    def Update(self,tick):
        if self.direction == 'up':
            self.current += tick
            self.canvas.itemconfig(self.id, text=int(np.floor(self.current)))
        else:
            self.current -= tick
            self.canvas.itemconfig(self.id, text=int(np.ceil(self.current)))

class ScoreTime(GameObject):
    def __init__(self,game,pos):
        super().__init__(game)
        self.game = game
        self.pos = pos
        self.canvas = game.gameManager.canvas
        self.scoreTime = 0
        self.id = self.canvas.create_text(self.pos[0], self.pos[1], text=round(self.scoreTime,2), font=("Arial", 60), fill=self.game.gameManager.color)

    def Update(self,tick):
            self.canvas.itemconfig(self.id, text=round(self.scoreTime,2))

    def CheckForHit(self,x,y):
        return False


class DoubleDuck(GameObject):
    def __init__(self,objHandler,canvas,config,color='cyan',speed=20,hp=500,method = 'linear'):

        self.config = config
        self.canvasObjects = []
        self.objHandler = objHandler
        self.positionHistory = []

        self.canvas = canvas
        self.canvas_height = self.canvas.winfo_height()
        self.canvas_width = self.canvas.winfo_width()

        #self.canvasObjects.append(self.bgId)
        #self.canvas.lower(self.bgId)

        #self.image = tk.PhotoImage(file='assets/duck2.png')
        self.origImage = Image.open('assets/duck2.png')
        self.origImageRight = Image.open('assets/duckright.png')

        self.duckSize = self.config["game"]["duckSize"]
        self.image = self.origImage.resize((self.duckSize, self.duckSize))
        # self.imgCam = ImageTk.PhotoImage(Image.open('assets/mockCam.png').resize())
        self.image = ImageTk.PhotoImage(self.image)
        #self.id = canvas.create_oval(0,0,50,50, fill=color)
        #self.id2 = canvas.create_oval(0,0,1,1, fill=color)
        self.id = canvas.create_image(0,0,image = self.image)
        self.id2 = canvas.create_image(0,0,image = self.image)
        #self.canvas.lift(self.id)
        #self.canvas.lift(self.id2)

        self.duck2Active = False
        self.duck1Alive = False
        self.duck2Alive = False
        self.canvasObjects.append(self.id)
        self.canvasObjects.append(self.id2)
        #self.id = canvas.create_rectangle(0, 0, 50, 50, fill=color)
        #self.color = color
        #self.speed = speed
        #self.moveType = method
        self.hpStart = hp
        self.hpCurrent = hp
        self.duckTime = self.config["game"]["duckTime"]
        self.duckSizeCurrent = self.duckSize
        self.duckWaitTime = 1

        print (self.canvas_width,self.canvas_height)
        self.InitWaitForDuck()

    def DuckImage(self,right,size):
        if right:
            image = self.origImageRight.resize((size, size))
        else:
            image = self.origImage.resize((size, size))
        return ImageTk.PhotoImage(image)

    def RandomizeDuckPos(self):
        self.timer = 0
        posCurr=self.canvas.coords(self.id)
        rand = np.random.rand(3)
        if rand[0] < 0.3:
            self.duckStartPos = (self.canvas_width*(0.1),self.canvas_height*(0.1+0.8*rand[1]))
            self.duckTargetPos = (self.canvas_width*(0.9),self.canvas_height * (0.1 + rand[2] * 0.8))

        elif rand[0] > 0.7:
            self.duckStartPos = (self.canvas_width*(0.9),self.canvas_height*(0.1+0.8*rand[1]))
            self.duckTargetPos = (self.canvas_width*(0.1),self.canvas_height * (0.1 + rand[2] * 0.8))

        elif rand[0] <0.5:
            self.duckStartPos = (self.canvas_width*(0.1+rand[1]*0.4),self.canvas_height*0.9)
            self.duckTargetPos = (self.canvas_width*(0.5+rand[2]*0.4),self.canvas_height * 0.1)

        else:
            self.duckStartPos = (self.canvas_width*(0.5+rand[1]*0.4),self.canvas_height*0.9)
            self.duckTargetPos = (self.canvas_width*(0.1+rand[2]*0.4),self.canvas_height * 0.1)

        self.canvas.coords(self.id,self.duckStartPos[0],self.duckStartPos[1])

        #rand = np.random.rand(3)
        #print (posCurr)
        #self.duckStartPos = (self.canvas_width*(0.2+rand[0]*0.6),self.canvas_height*0.8)
        #print (self.duckStartPos)
        #self.duckTargetPos = (self.canvas_width*(0.2+rand[1]*0.6),self.canvas_height * (0.2 + rand[2] * 0.3))

        #print (self.duckTargetPos)
        #self.canvas.move(self.id, self.duckStartPos[0] - posCurr[0], self.duckStartPos[1] - posCurr[1])

        if self.duck2Active:
            rand = np.random.rand(3)
            if rand[0] < 0.3:
                self.duckStartPos2 = (self.canvas_width*(0.1),self.canvas_height*(0.1+0.8*rand[1]))
                self.duckTargetPos2 = (self.canvas_width*(0.9),self.canvas_height * (0.1 + rand[2] * 0.8))
            elif rand[0] > 0.7:
                self.duckStartPos2 = (self.canvas_width*(0.9),self.canvas_height*(0.1+0.8*rand[1]))
                self.duckTargetPos2 = (self.canvas_width*(0.1),self.canvas_height * (0.1 + rand[2] * 0.8))
            elif rand[0] <0.5:
                self.duckStartPos2 = (self.canvas_width*(0.1+rand[1]*0.4),self.canvas_height*0.9)
                self.duckTargetPos2 = (self.canvas_width*(0.5+rand[2]*0.4),self.canvas_height * 0.1)
            else:
                self.duckStartPos2 = (self.canvas_width*(0.5+rand[1]*0.4),self.canvas_height*0.9)
                self.duckTargetPos2 = (self.canvas_width*(0.1+rand[2]*0.4),self.canvas_height * 0.1)

            #posCurr = self.canvas.coords(self.id2)
            #rand = np.random.rand(3)
            # print (posCurr)
            #self.duckStartPos2 = (self.canvas_width*(0.2+rand[0]*0.6),self.canvas_height*0.8)
            # print (self.duckStartPos)
            #self.duckTargetPos2 = (self.canvas_width*(0.2+rand[1]*0.6),self.canvas_height * (0.2 + rand[2] * 0.3))
            # print (self.duckTargetPos)
            # self.canvas.move(self.id, self.duckStartPos[0] - posCurr[0], self.duckStartPos[1] - posCurr[1])
            self.canvas.coords(self.id2,self.duckStartPos2[0],self.duckStartPos2[1])

        self.objHandler.duckSound.play()


    def DuckMovement(self,tick):
        self.timer +=tick

        if self.duck1Alive:

            pos = self.canvas.coords(self.id)
            self.duckSizeCurrent = self.duckSizeCurrent-20*tick
        #print (self.duckSizeCurrent)
        #directionRight = False if self.duckStartPos[0]>self.duckTargetPos[0] else True
        #print (self.duckStartPos[0]>self.duckTargetPos)
        #self.canvas.itemconfigure(self.id,image=self.DuckImage(directionRight,int(self.duckSizeCurrent)))
        #  mach ente kleiner self.canvas.coords(self.id, pos[0] + 3 * tick, pos[1] + 3 * tick, pos[2] - 3 * tick, pos[3] - 3 * tick)
            self.canvas.move(self.id, self.duckStartPos[0]+(self.duckTargetPos[0]-self.duckStartPos[0])*self.timer/self.duckTime -pos[0], self.duckStartPos[1]+(self.duckTargetPos[1]-self.duckStartPos[1])*self.timer/self.duckTime-pos[1])

        if self.duck2Active and self.duck2Alive:
            pos = self.canvas.coords(self.id2)
            self.canvas.move(self.id2, self.duckStartPos2[0]+(self.duckTargetPos2[0]-self.duckStartPos2[0])*self.timer/self.duckTime -pos[0], self.duckStartPos2[1]+(self.duckTargetPos2[1]-self.duckStartPos2[1])*self.timer/self.duckTime-pos[1])



        if self.timer > self.duckTime:
            self.InitWaitForDuck()
        elif self.duck1Alive == False and self.duck2Alive == False and self.duck2Active:
            self.InitWaitForDuck()
        elif self.duck1Alive == False and self.duck2Active == False:
            self.InitWaitForDuck()

    def Update(self, tick):
        if self.duckWait:
            self.WaitForDuck(tick)
        else:
            self.DuckMovement(tick)
        return

    def InitWaitForDuck(self):
        self.duckSizeCurrent=self.duckSize
        if self.objHandler.duckCounter ==10:
            self.duck2Active = True
        self.objHandler.duckCounter += 1
        if self.duck2Active:
            self.objHandler.duckCounter +=1
        self.hitDucks = 0
        print (self.objHandler.duckCounter)
        self.timer = 0
        self.waitTime = np.random.rand(1)*2+self.duckWaitTime
        self.canvas.coords(self.id,-100,-100)
        self.canvas.coords(self.id2, -100, -100)
        self.duckWait = True

    def WaitForDuck(self,tick):
        self.timer +=tick
        if self.timer > self.waitTime:
            self.objHandler.shotsPerDublette = 0
            self.duckWait = False
            self.RandomizeDuckPos()
            self.duck1Alive = True
            if self.duck2Active:
                self.duck2Alive = True


    def CheckForHit(self,x,y):
        self.objHandler.shotsPerDublette +=1
        hitsomething = False
        pos = self.canvas.coords(self.id)
        radius = self.duckSize*2/3
        mid = pos
        #self.id4 = self.canvas.create_oval(pos[0]-radius, pos[1]-radius, pos[0]+radius,pos[1]+radius, fill='red')
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.canvas.coords(self.id,-100,-100)
            self.duck1Alive = False
            hitsomething = True
            self.objHandler.hits +=1
        pos = self.canvas.coords(self.id2)
        radius = self.duckSize
        mid = pos
        diff = np.sqrt((x - mid[0]) ** 2 + (y - mid[1]) ** 2)
        if diff <= radius:
            self.canvas.coords(self.id2,-100,-100)
            self.duck2Alive = False
            hitsomething = True
            self.objHandler.hits += 1
        if self.duck2Active:
            if self.hitDucks ==2:
                self.InitWaitForDuck()
        elif self.hitDucks ==1:
            self.InitWaitForDuck()
        if hitsomething:
            self.objHandler.duckDeadSound.play()
        return hitsomething




#class Score(GameObject):
#    def __init__(self,game,canvas,hits,shotsFired):
#        super().__init__(game)
#        self.game = game
#        self.canvas = game.gameManager.canvas
#        self.positionHistory = []
#        self.objHandler = objHandler
#        self.hitperc = 0
#        if shotsFired != 0:
#            self.hitperc = hits/shotsFired
#            self.score = hits*self.hitperc
#        else:
#            self.score=0
#        if self.objHandler.scoreTimer > 0:
#            self.canvasObjects.append(
#                self.canvas.create_text(self.canvas.winfo_width() / 2, self.canvas.winfo_height() * 6 / 7,
#                                    text="AvTimeToHit: {:.2f}".format(self.objHandler.scoreTimer / hits),
#                                    font=("Arial", 40), fill="darkgreen"))
#        #    self.score = self.score/self.objHandler.scoreTimer*hits
#        self.canvasObjects.append(self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height()*2/7, text="Score: {:.2f}".format(self.score),
#                                                font=("Arial", 40), fill="darkgreen"))
#        self.canvasObjects.append(self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height()*3/7, text="Hits: {:.0f}".format(hits),
#                                                font=("Arial", 40), fill="darkgreen"))
#        self.canvasObjects.append(self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height()*4/7, text="ShotsFired: {:.0f}".format(shotsFired),
#                                                font=("Arial", 40), fill="darkgreen"))
#        self.canvasObjects.append(self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height()*5/7, text="HitPercent: {:.1f}%".format(self.hitperc*100),
#                                                font=("Arial", 40), fill="darkgreen"))
#
#    def Update(self,tick):
#        pass
