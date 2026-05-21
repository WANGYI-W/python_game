import pygame as pyg
import math
import random
import tkinter as tk

pyg.init()
screen=pyg.display.set_mode((600,800))
pyg.display.set_caption("zhuan pan")
food=[]

try:
    with open("food.txt","r",encoding="utf-8") as file:
        temp=file.read()
        if len(temp)>=2:
            food=temp.split(",")
        elif len(temp)==1:
            food=temp
        file.close()
except:
    d=10
d=10
long=150#针长
point=[]
arecolor=[]
COLORS = [
    (255, 0, 0),    # 红
    (0, 255, 0),    # 绿
    (0, 0, 255),    # 蓝
    (255, 255, 0),  # 黄
    (255, 0, 255),  # 紫
    (0, 255, 255),  # 青
    (255, 165, 0),  # 橙
    (255, 192, 203) # 粉
]

def putfont(ch,size,x,y):
    font=pyg.font.Font("msyh.ttc",size)
    screen.blit(font.render(ch,True,(0,0,0)),(x,y))

def putzheng(angle):#弧度
    y=long*math.sin(angle)
    x=long*math.cos(angle)
    dx=(long+3*d)*math.cos(angle)
    dy=(long+3*d)*math.sin(angle)
    k=-(x/y)
    x1=x-d/(math.sqrt(math.pow(k,2))+1)
    x2=x+d/(math.sqrt(math.pow(k,2))+1)
    y1=y-d*k/(math.sqrt(math.pow(k,2))+1)
    y2=y+d*k/(math.sqrt(math.pow(k,2))+1)
    pyg.draw.line(screen,(0,0,0),(300,500),(300+x,500-y),3)
    pyg.draw.polygon(screen,(0,0,0),[(300+x1,500-y1),(300+x2,500-y2),(300+dx,500-dy)])

def putp():
    pyg.draw.rect(screen,(0,0,0),(220,100,160,70),1)
    pyg.draw.rect(screen,(0,0,0),(20,100,160,70),1)
    pyg.draw.rect(screen,(0,0,0),(420,100,160,70),1)
    pyg.draw.circle(screen,(0,0,0),(300,500),250,1)
    putfont("开始",50,250,100)
    putfont("添加",50,50,100)
    putfont("删除",50,450,100)
    if len(food)>=2:
        num=(2*math.pi)/len(food)
    for i in range(len(food)):
        arecolor.append(random.choice(COLORS))
        while i>0 and (arecolor[i]==arecolor[i-1] or arecolor[i]==arecolor[(i+1)%len(arecolor)]):
            arecolor.pop()
            arecolor.append(random.choice(COLORS))
    if len(food)>=2:
        for i in range(len(food)):
            point.clear()
            point.append((300,500))
            for j in range(int(i*num*10000),int((i+1)*10000*num)):
                y=250*math.sin(j/10000)
                x=250*math.cos(j/10000)
                point.append((300+x,500+y))
            pyg.draw.polygon(screen,arecolor[i],point)
            pyg.draw.circle(screen,(255, 0, 0),(300,500),10)
        for i in range(len(food)):
            fontsize=50
            name=food[i]
            namelong=len(name)
            for j in range(namelong):
                x=(200-j*fontsize)*math.cos((i*num+(i+1)*num)/2)
                y=(200-j*fontsize)*math.sin((i*num+(i+1)*num)/2)
                if y<0:
                    putfont(name[j],fontsize-5,300-fontsize/2+x,500-50-y)
                else:
                    putfont(name[j],fontsize-5,300-fontsize/2+x,500-y)
    else:
        putfont("至少添加两个",50,150,0)

def add():
    def test(a):
        global food
        text0 = ent.get("1.0","end")
        food.append(text0[:-1])
        root.destroy()
    root=tk.Tk()
    root.title("输入名称")
    root.geometry("300x200+300+300")
    ent=tk.Text(root,height=10)
    ent.pack()
    button=tk.Button(root,text="完成")
    button.pack()
    button.bind("<Button-1>",test)
    root.mainloop()

def delet():
    def test(a):
        global food
        text0 = ent.get("1.0","end")
        food.remove(text0[:-1])
        root.destroy()
    root=tk.Tk()
    root.title("输入名称")
    root.geometry("300x200+300+300")
    ent=tk.Text(root,height=10)
    ent.pack()
    button=tk.Button(root,text="完成")
    button.pack()
    button.bind("<Button-1>",test)
    root.mainloop()

def main():
    clock=pyg.time.Clock()
    running=True
    target=90
    site=90
    while running:
        screen.fill((255,255,255))
        for event in pyg.event.get():
            if event.type==pyg.QUIT:
                running=False
            elif event.type == pyg.MOUSEBUTTONDOWN:
                if(event.pos[0]>220 and event.pos[0]<380 and event.pos[1]>100 and event.pos[1]<170):
                    target=random.randint(91,450)+random.randint(3,6)*360
                    site=site%360
                if(event.pos[0]>20 and event.pos[0]<180 and event.pos[1]>100 and event.pos[1]<170):
                    add()
                if(event.pos[0]>420 and event.pos[0]<580 and event.pos[1]>100 and event.pos[1]<170):
                    delet()
        
        putp()
        if site<target:
            if target-site<360 and target-site>=240:
                site+=10
            elif target-site<240 and target-site>=140:
                site+=8
            elif target-site<140 and target-site>=80:
                site+=6
            elif target-site<80 and target-site>=40:
                site+=4
            elif target-site<40 and target-site>=10:
                site+=2
            elif target-site<10 and target-site>=5:
                site+=1
            elif target-site<5:
                site+=0.5
            else :
                site+=12
        putzheng(math.pi/180*site)

        pyg.display.flip()
        clock.tick(60)
    pyg.quit()
    with open("food.txt","w",encoding="utf-8") as file:
        for i in range(len(food)):
            file.write(food[i])
            if i<len(food)-1:
                file.write(',')
        file.close()

if __name__=="__main__":
    main()