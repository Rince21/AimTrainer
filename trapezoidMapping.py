import numpy as np


gameArea = [720,480]
gameCalibPoint1 = [20,20]
gameCalibPoint2 = [700,20]
gameCalibPoint3 = [700,460]
gameCalibPoint4 = [20,460]

camArea = [1280,720]
#p1 = [ 0, 70]
#p2 = [1000,80]
#p3 = [1100,640]
#p4 = [120,650]
p1 = [ 70, 410]
p2 = [1000,420]
p3 = [1100,40]
p4 = [120,50]
trapez = [p1,p2,p3,p4]

def QuadToTrapez(quad,trapez):      # p1: links unten, p2: rechts unten, p3: rechts oben, p4: links oben
    x12 = p1[0]+ (p2[0]-p1[0])*quad[0]
    y12 = p1[1]+ (p2[1]-p1[1])*quad[0]
    x43 = p4[0]+ (p3[0]-p4[0])*quad[0]
    y43 = p4[1]+ (p3[1]-p4[1])*quad[0]

    xt = x12+(x43-x12)*quad[1]
    yt = y12+(y43-y12)*quad[1]

    return (xt,yt)

#print (QuadToTrapez([0,0],trapez))
#print (QuadToTrapez([0.5,0.5],trapez))
#print (QuadToTrapez([0.9,0.9],trapez))
#print (QuadToTrapez([1,1],trapez))

def TrapezToQuad(rect, camCalibPoints):
    #x1 = p1[0]
    #y1 = p1[1]
    #x2 = p2[0]
    #y2 = p2[1]
    #x3 = p3[0]
    #y3 = p3[1]
    #x4 = p4[0]
    #y4 = p4[1]

    x1 = camCalibPoints[3][0]
    y1 = camCalibPoints[3][1]
    x2 = camCalibPoints[2][0]
    y2 = camCalibPoints[2][1]
    x3 = camCalibPoints[1][0]
    y3 = camCalibPoints[1][1]
    x4 = camCalibPoints[0][0]
    y4 = camCalibPoints[0][1]
    xt = rect[0]
    yt = rect[1]
    xteil1= x3*y1 - 2*x4*y1 + xt*y1 + x4*y2 - xt*y2 - x1*y3 + xt*y3 +2*x1*y4 - x2*y4 - xt*y4 - x1*yt + x2*yt - x3*yt + x4*yt
    xteil4 = (2 * (x3 * (y1 - y2) + x4 * (-y1 + y2) - (x1 - x2) * (y3 - y4)))
    xteil2= 2*(xt* (-y1 + y4) +  x4 *(y1 - yt) + x1* (-y4 + yt))
    xn = (xteil1+ np.sqrt(xteil1*xteil1+xteil2*xteil4))/xteil4
    #print(xn,xteil1,xteil2,xteil4)

    yteil4 = 2* (-((x1 - x4) *(y2 - y3)) + x2* (y1 - y4) + x3 *(-y1 + y4))
    yteil1 = 2* x2 *y1 - x3* y1 - xt *y1 - 2* x1* y2 + x4* y2 + xt* y2 + x1* y3 - xt* y3 -x2* y4 + xt* y4 + x1* yt - x2* yt + x3* yt - x4* yt
    #yteil2 = xt* y1 - xt *y2 - x1 *y3 + xt *y3 + 2 *x1* y4 - x2 *y4 - xt* y4 +  x3* (y1 - yt) - x1* yt + x2 *yt + x4* (-2 *y1 + y2 + yt)
    yteil2 = xteil1
    yteil3=4 *(x3 *(y1 - y2) +  x4 *(-y1 + y2) - (x1 - x2)* (y3 - y4))* (xt *(-y1 + y4) +  x4* (y1 - yt) + x1 *(-y4 + yt))

    yn =(yteil1+np.sqrt(yteil2*yteil2+yteil3)) /yteil4
    #print(yn,yteil1, yteil2, yteil3, yteil4)
    return(xn,yn)
    #return


#camCalibPoints=[[170,423],[467,425],[460,269],[177,263]]
#camCalibPoints=[[200,400],[600,225],[420,50],[180,60]]
#newPoints = [camCalibPoints[3],camCalibPoints[2],camCalibPoints[1],camCalibPoints[0]]

#coords = RectToQuad([220,423],camCalibPoints)
#print (coords)

#camCalibPoints = [[250,260],[1200,255],[1100,900],[245,800]]
#print(RectToQuad([170,423],camCalibPoints))
#print(RectToQuad([900,900],camCalibPoints))


def QuadToRect(quad,beamerResolution,areaReduction):  #where the crosses are in the calibrationScreen
    x = beamerResolution[0]*areaReduction + beamerResolution[0]*(1-2*areaReduction)*quad[0]
    y = beamerResolution[1]*areaReduction + beamerResolution[1]*(1-2*areaReduction)*quad[1]
    return (x,y)

#print (QuadToRect(coords,[1280,720]))

#print (GamePointFromQuad(RectToQuad([200,400])))
#print (QuadToRect([0,0.5]))
#print (QuadToRect([0.5,0.5]))
#print (QuadToRect([1,1]))
#print (QuadToRect([1,0.5]))
#A = sym.MatrixSymbol('A',2,2)
#B = sym.MatrixSymbol('B',2,2)

#[170 467 263 425]
#(131, 101)