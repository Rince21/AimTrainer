import pandas as pd
import datetime as dt
import os

#print (os.environ['COMPUTERNAME'])

#computername = os.environ['COMPUTERNAME']

scoreBIN ="./score.csv"

def SaveScore(game,score,hitperc,hits,shots,time=""):
    string = "\n"+str(os.environ['COMPUTERNAME'])+";"+str(game) + ";" + dt.datetime.now().strftime("%Y%m%d%H%M") + ";" + str(score) + ";" +str(hitperc)+";"+ str(hits) + ";" + str(shots) + ";"+ str(time)
    with open(scoreBIN, "a", encoding='utf-8', errors='ignore') as file:
        file.write(string)
    return

#SaveScore("targets",140,100,120,120,"")
#SaveScore("ducks",31,100,30,30,time=60)

def ReadScore(game):
    fulltable = pd.read_csv(scoreBIN, sep=";")
    table = fulltable.loc[fulltable["host"]==os.environ["COMPUTERNAME"]]
    #print(table.head)
    #print(table.loc[table["game"]==game])

    highScore = table.loc[table["score"]==table["score"].max()].head(n=1)
    #print (highScore)
    print (highScore["score"].iloc[0],highScore["hits"].iloc[0])

ReadScore("targets")
ReadScore("ducks")


def CalcScore(game,hits,shots,time=""):
    hitperc = hits / shots
    if game =="targets" or game == "mozambique":
        score = hits*hitperc
        score = f"{score:.2f}"
    if game == "ducks"  or game == "mozambiquedraw":
        score = time/hitperc
        score = f"{score:.2f}"
    hitperc = f"{hitperc:.2f}"
    return hitperc, score

#print (CalcScore("targets",28,30))
#print (CalcScore("ducks",27,30,time=26.574))