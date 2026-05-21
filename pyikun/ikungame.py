import pygame as pyg
import random
import time
pyg.init()
pyg.mixer.init()
font=pyg.font.Font(None,80)
img=[pyg.transform.scale(pyg.image.load("ikunshu\image1.jpg"),(150,200)),
     pyg.transform.scale(pyg.image.load("ikunshu\image2.jpg"),(150,200)),
     pyg.transform.scale(pyg.image.load("ikunshu\image3.jpg"),(150,200)),
     pyg.transform.scale(pyg.image.load("ikunshu\image4.jpg"),(150,200))]
imgy=[[-300,-300,-300,-300,-300],[-300,-300,-300,-300,-300],
      [-300,-300,-300,-300,-300],[-300,-300,-300,-300,-300]]
music=[pyg.mixer.Sound("ikunshu\\bgm.mp3"),
       pyg.mixer.Sound("ikunshu\\efm.mp3"),
       pyg.mixer.Sound("ikunshu\\end.mp3")]
screen=pyg.display.set_mode((600,880))
pyg.display.set_caption("iknu")
vv=5
musicst="ON"

def putfont(ch,size,x,y,re=0,ye=0,bu=0):
    font=pyg.font.Font(None,size)
    screen.blit(font.render(ch,True,(re,ye,bu)),(x,y))

def putimg(n,v):
    if n%200==0:
        a=random.randint(0,3)
        for i in range(0,5):
            if imgy[a][i]==-300:
                imgy[a][i]+=100
                break
            
    for i in range(0,4):
        for j in range(1,5):
            if imgy[i][j]>=800:
                imgy[i][j]=-300
                return False
            if imgy[i][j]!=-300:
                imgy[i][j]+=v
                screen.blit(img[i],(150*i,imgy[i][j]))
    return True

def startpage():
    screen.fill((150,150,150))
    run=True
    while run:
        pos=pyg.mouse.get_pos()
        mouse=pyg.mouse.get_pressed()
        for event in pyg.event.get():
            if event.type==pyg.QUIT:
                run=False
                return "over"
        if pos[0]>100 and pos[0]<500 and pos[1]>400 and pos[1]<500 and mouse[0]:
            return "start"
        if pos[0]>200 and pos[0]<400 and pos[1]>520 and pos[1]<600 and mouse[0]:
            return "set"
        if pos[0]>200 and pos[0]<400 and pos[1]>620 and pos[1]<700 and mouse[0]:
            run=False
            return "over"
        #welcome
        putfont("welcome!",150,60,200,150)
        #start game
        pyg.draw.line(screen,(0,0,0),(100,400),(500,400),2)
        pyg.draw.line(screen,(0,0,0),(100,500),(500,500),2)
        pyg.draw.line(screen,(0,0,0),(100,400),(100,500),2)
        pyg.draw.line(screen,(0,0,0),(500,400),(500,500),2)
        #set
        pyg.draw.line(screen,(0,0,0),(200,520),(400,520),2)
        pyg.draw.line(screen,(0,0,0),(200,600),(400,600),2)
        pyg.draw.line(screen,(0,0,0),(200,520),(200,600),2)
        pyg.draw.line(screen,(0,0,0),(400,520),(400,600),2)
        #exit
        pyg.draw.line(screen,(0,0,0),(200,620),(400,620),2)
        pyg.draw.line(screen,(0,0,0),(200,700),(400,700),2)
        pyg.draw.line(screen,(0,0,0),(200,620),(200,700),2)
        pyg.draw.line(screen,(0,0,0),(400,620),(400,700),2)
        putfont("start game",100,120,420)
        putfont("set",100,250,525)
        putfont("EXIT",100,215,630)

        pyg.display.flip()
        pyg.time.Clock().tick(30)

def gamepage():
    n=0
    score=0
    if musicst=="ON":
        music[0].play(loops=-1)
    running=True
    while(running):
        for event in pyg.event.get():
            if event.type==pyg.QUIT:
                running=False
                return "over"
            if event.type==pyg.KEYDOWN:
                if event.key==pyg.K_a:
                    for i in range(5):
                        if imgy[0][i]>=600:
                            score+=1
                            if musicst=="ON":
                                music[1].play()
                            imgy[0][i]=-300
                if event.key==pyg.K_s:
                    for i in range(5):
                        if imgy[1][i]>=600:
                            score+=1
                            if musicst=="ON":
                                music[1].play()
                            imgy[1][i]=-300
                if event.key==pyg.K_k:
                    for i in range(5):
                        if imgy[2][i]>=600:
                            score+=1
                            if musicst=="ON":
                                music[1].play()
                            imgy[2][i]=-300
                if event.key==pyg.K_l:
                    for i in range(5):
                        if imgy[3][i]>=600:
                            score+=1
                            if musicst=="ON":
                                music[1].play()
                            imgy[3][i]=-300

        screen.fill((250,250,250))
        running=putimg(n,vv)
        pyg.draw.line(screen,(0,0,0),(150,0),(150,880),1)
        pyg.draw.line(screen,(0,0,0),(300,0),(300,850),1)
        pyg.draw.line(screen,(0,0,0),(450,0),(450,850),1)
        pyg.draw.line(screen,(0,0,0),(0,800),(600,800),1)
        pyg.draw.line(screen,(0,0,0),(0,850),(600,850),1)
        putfont("A",80,52,802)
        putfont("S",80,202,802)
        putfont("K",80,352,802)
        putfont("L",80,502,802)
        putfont("score:",40,0,852)
        putfont(str(score),40,152,852)
        n+=vv
        n=n%800

        pyg.display.flip()
        pyg.time.Clock().tick(60)
    for i in range(4):
        for j in range(5):
            imgy[i][j]=-300
    if musicst=="ON":
        music[0].stop()
        music[2].play()
    putfont("score:"+str(score),100,150,300,250)
    pyg.display.flip()
    return "end"

def endpage():
    run=True
    while run:
        pos=pyg.mouse.get_pos()
        mouse=pyg.mouse.get_pressed()
        for event in pyg.event.get():
            if event.type==pyg.QUIT:
                run=False
                return "over"
        #try again
        pyg.draw.line(screen,(0,0,0),(100,400),(500,400),2)
        pyg.draw.line(screen,(0,0,0),(100,500),(500,500),2)
        pyg.draw.line(screen,(0,0,0),(100,400),(100,500),2)
        pyg.draw.line(screen,(0,0,0),(500,400),(500,500),2)
        putfont("try again",100,160,420)
        #menu
        pyg.draw.line(screen,(0,0,0),(200,520),(400,520),2)
        pyg.draw.line(screen,(0,0,0),(200,600),(400,600),2)
        pyg.draw.line(screen,(0,0,0),(200,520),(200,600),2)
        pyg.draw.line(screen,(0,0,0),(400,520),(400,600),2)
        putfont("menu",100,210,530)
        if pos[0]>100 and pos[0]<500 and pos[1]>400 and pos[1]<500 and mouse[0]:
            run=False
            return "start"
        if pos[0]>200 and pos[0]<400 and pos[1]>520 and pos[1]<600 and mouse[0]:
            run=False
            return "init"
        pyg.display.flip()
        pyg.time.Clock().tick(15)

def setpage():
    global musicst
    global vv
    run=True
    while run:
        pyg.display.flip()
        pyg.time.Clock().tick(15)
        screen.fill((150,150,150))
        pos=pyg.mouse.get_pos()
        mouse=pyg.mouse.get_pressed()
        for event in pyg.event.get():
            if event.type==pyg.QUIT:
                run=False
                return "over"
        pyg.draw.line(screen,(0,0,0),(150,200),(450,200),2)
        pyg.draw.line(screen,(0,0,0),(150,300),(450,300),2)
        pyg.draw.line(screen,(0,0,0),(150,400),(450,400),2)
        pyg.draw.line(screen,(0,0,0),(150,500),(450,500),2)
        pyg.draw.line(screen,(0,0,0),(150,600),(450,600),2)
        pyg.draw.line(screen,(0,0,0),(150,700),(450,700),2)
        pyg.draw.line(screen,(0,0,0),(150,200),(150,700),2)
        pyg.draw.line(screen,(0,0,0),(450,200),(450,700),2)
        putfont("EASY",80,160,230)
        putfont("MEDIUM",80,160,330)
        putfont("LIMIT",80,160,430)
        putfont("MUSIC "+musicst,80,160,530)
        putfont("MENU",80,160,630)
        if vv==5:
            putfont("EASY +",80,160,230)
        if vv==8:
            putfont("MEDIUM +",80,160,330)
        if vv==10:
            putfont("LIMIT +",80,160,430)
        if pos[0]>150 and pos[0]<450 and pos[1]>200 and pos[1]<300 and mouse[0]:
            vv=5
        if pos[0]>150 and pos[0]<450 and pos[1]>300 and pos[1]<400 and mouse[0]:
            vv=8
        if pos[0]>150 and pos[0]<450 and pos[1]>400 and pos[1]<500 and mouse[0]:
            vv=10
        if pos[0]>150 and pos[0]<450 and pos[1]>600 and pos[1]<700 and mouse[0]:
            run=False
            return "init"
        if pos[0]>150 and pos[0]<450 and pos[1]>500 and pos[1]<600 and mouse[0]:
            if musicst=="ON":
                musicst="OFF"
            else:
                musicst="ON"
        

temp="init"
temp=startpage()
while 1:
    if temp=="init":
        temp=startpage()
    elif temp=="start":
        temp=gamepage()
    elif temp=="set":
        temp=setpage()
    elif temp=="end":
        temp=endpage()
    elif temp=="over":
        break
    time.sleep(0.5)
pyg.quit()