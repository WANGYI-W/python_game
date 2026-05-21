import pygame
import random
import math

# 初始化pygame
pygame.init()

# 设置窗口大小
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Merry Christmas")


# 颜色定义
a=0
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
partice=[]
music=[pygame.mixer.Sound("res\\bgm.mp3")]
music[0].set_volume(0.1)
music[0].play(loops=-1)

#(255,240,200)
mycolordir=["红色系","绿色系","蓝色系","金色系","白色系"]
mycolor= {
    "pao":(255,240,200),
    "红色系": [
        (255, 0, 0),        # 正红
        (220, 20, 60),      # 深红
        (255, 69, 0),       # 橙红
        (255, 105, 180),    # 热粉红
        (206,32,41),
        (255,102,75),
        (255,95,192),
        (255,240,200),
    ],
    "绿色系": [
        (0, 255, 0),        # 亮绿
        (50, 205, 50),      # 酸橙绿
        (0, 255, 127),      # 春绿
        (124, 252, 0),      # 草坪绿
        (255,240,200),
    ],
    "蓝色系": [
        (0, 0, 255),        # 深蓝
        (30, 144, 255),     # 道奇蓝
        (0, 191, 255),      # 天蓝
        (138, 43, 226),     # 紫蓝
        (240, 255, 255),    # 淡蓝白
        (62,0,249),
        (23, 56, 183),	
        (51, 64, 219),
        (80, 77, 244),
        (222, 91, 248),
        (239, 232, 255),
        (255,240,200),
    ],
    "金色系": [
        (255, 215, 0),      # 黄金
        (255, 255, 0),      # 纯黄
        (255, 165, 0),      # 橙色
        (218, 165, 32),     # 古金
        (255,252,175),
        (255,223,0),
        (255,240,200),
    ],
    "白色系": [
        (255, 255, 255),    # 纯白
        (255, 250, 250),    # 雪白
        (245, 245, 245),    # 烟白
        (255,240,200),
    ]}

def putfont(ch,size,x,y,re=0,ye=0,bu=0):
    font=pygame.font.Font("res\\ITCBLKAD.ttf",size)
    screen.blit(font.render(ch,True,(re,ye,bu)),(x,y))

class Particle:
    def __init__(self, x, y, color,colordir):
        self.life = 200  # 粒子寿命
        self.state=0
        self.radius = random.randint(1, 3)
        self.color = color
        if random.random()<0.1:
            self.life=400
            self.state=1
            self.radius = random.randint(1, 2)
        if random.random()<0.1 and self.state==0:
            self.color=(255,255,255)
        if random.random()<0.1 and self.state==0:
            self.color=random.choice(mycolor[colordir])
        self.x = x
        self.y = y
        self.hx = []
        self.hy = []
        self.speed = random.uniform(2, 6)
        self.angle = random.uniform(0, 2 * math.pi)
        self.vx = math.cos(self.angle) * self.speed/10
        self.vy = math.sin(self.angle) * self.speed/10
        self.gravity = 0.002
        self.alpha = 255  # 透明度
        

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravity
        if len(self.hx)>60:
            self.hx.pop(0)
            self.hy.pop(0)
        self.hx.append(self.x)
        self.hy.append(self.y)
        self.life -= 1
        if not self.state:
            self.alpha = int(self.life * 1.25)  # 随着寿命减少而变透明
        else:
            self.alpha = int(self.life * 0.63)  # 随着寿命减少而变透明

        
    def draw(self, surface):
        if self.life > 0:
            # 创建一个临时surface来绘制带透明度的粒子self.radius * 30
            temp_surface = pygame.Surface((self.radius*2, self.radius*2), pygame.SRCALPHA)
            for i in range(len(self.hx)):
                if i%4==0 and self.state==0:
                    pygame.draw.circle(temp_surface, (*self.color, self.alpha),
                                (self.radius, self.radius),self.radius)
                elif i%2==0:
                    pygame.draw.circle(temp_surface, (*self.color, self.alpha),
                                (self.radius, self.radius),self.radius)
                surface.blit(temp_surface, (int(self.hx[i] - self.radius), int(self.hy[i] - self.radius)))
            
    def is_dead(self):
        return self.life <= 0

class Firework:
    def __init__(self):
        self.x = random.randint(200, WIDTH - 150)
        self.sx=self.x
        self.y = 0.075*self.x+500
        self.movestate=0
        self.colordir=random.choice(mycolordir)
        self.bangcolor = random.choice(mycolor[self.colordir])
        self.color = mycolor["pao"]
        self.speed = random.uniform(1.3, 3)
        self.particles = []
        self.exploded = False
        self.target_y = random.randint(50, HEIGHT // 2)

        
    def update(self):
        if not self.exploded:
            if not self.movestate:
                self.x-=0.2
                if self.x<=self.sx-1:
                    self.movestate=1
            else:
                self.x+=0.2
                if self.x>=self.sx+1:
                    self.movestate=0
            self.y -= self.speed
            if self.y <= self.target_y:
                self.explode()
        else:
            for particle in self.particles[:]:
                particle.update()
                if particle.is_dead():
                    self.particles.remove(particle)
                    
    def draw(self, surface):
        if not self.exploded:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), 3)
            # 绘制尾迹
            for i in range(5):
                pos_y = self.y + i * 3
                alpha = 255 - i * 10
                if alpha > 0:
                    temp_surface = pygame.Surface((3, 3), pygame.SRCALPHA)
                    pygame.draw.circle(temp_surface, (*self.color, alpha), (1, 1), 1)
                    surface.blit(temp_surface, (int(self.x - 1), int(pos_y - 1)))
        else:
            for particle in self.particles:
                particle.draw(surface)
                
    def explode(self):
        self.exploded = True
        # 创建爆炸粒子
        num_particles = random.randint(50, 150)
        for _ in range(num_particles):
            self.particles.append(Particle(self.x, self.y, self.bangcolor,self.colordir))
            
    def is_done(self):
        return self.exploded and len(self.particles) == 0

def hum(x):
    pygame.draw.line(screen,(245,245,220),(x-4,(x-4)*0.075+500),(x-4,(x-4)*0.075+500-20),3)
    pygame.draw.line(screen,(245,245,220),(x+4,(x+4)*0.075+500),(x+4,(x+4)*0.075+500-20),3)
    pygame.draw.line(screen,(255,255,255),(x-8,0.075*x+500-30),(x-12,0.075*x+500-20),2)
    pygame.draw.line(screen,(255,255,255),(x+8,0.075*x+500-30),(x+12,0.075*x+500-20),2)
    #pygame.draw.circle(screen,(255,255,255),(x, 0.075*x+500-20),8,draw_bottom_left=True,draw_bottom_right=True)
    pygame.draw.polygon(screen,(211,211,211),[(x-10,0.075*x+500-10),(x-8,0.075*x+500-30),
                                              (x+8,0.075*x+500-30),(x+10,0.075*x+500-10)])
    pygame.draw.circle(screen,(211,211,211),(x, 0.075*x+500-30),8,draw_top_left=True,draw_top_right=True)
    pygame.draw.circle(screen,(255,255,255),(x, 0.075*x+500-43),5)
    pygame.draw.line(screen,(220,201,170),(x-4,0.075*x+462),(x+3,0.075*x+462),3)
    y=0.075*x+500-45
    xt=25
    yt=20
    pointhat1=[(x-145/xt,y-116/yt),(x-96/xt,y-194/yt),(x-69/xt,y-211/yt),(x-56/xt,y-227/yt),(x-43/xt,y-239/yt),(x-31/xt,y-247/yt),(x-23/xt,y-252/yt),(x-10/xt,y-255/yt),
               (x,y-260/yt),(x+10/xt,y-248/yt),(x+20/xt,y-242/yt),(x+30/xt,y-232/yt),(x+40/xt,y-225/yt),(x+50/xt,y-208/yt),(x+70/xt,y-179/yt),(x+127/xt,y-72/yt),
               (x+100/xt,y-56/yt),(x+80/xt,y-47/yt),(x+60/xt,y-41/yt),(x+40/xt,y-38/yt),(x+20/xt,y-34/yt),(x+5/xt,y-33/yt),(x-10/xt,y-34/yt),
               (x-30/xt,y-36/yt),(x-50/xt,y-41/yt),(x-70/xt,y-49/yt),(x-90/xt,y-55/yt),(x-110/xt,y-66/yt),(x-122/xt,y-73/yt),(x-54/xt,y-151/yt),(x-7/xt,y-210/yt),
               (x-6/xt,y-217/yt),(x-13/xt,y-217/yt),(x-75/xt,y-172/yt),]
    pointhat2=[(x-122/xt,y-73/yt),(x-110/xt,y-66/yt),(x-90/xt,y-55/yt),(x-70/xt,y-49/yt),(x-50/xt,y-41/yt),(x-30/xt,y-36/yt),(x-10/xt,y-34/yt),
               (x+5/xt,y-33/yt),(x+20/xt,y-34/yt),(x+40/xt,y-38/yt),(x+60/xt,y-41/yt),(x+80/xt,y-47/yt),(x+100/xt,y-56/yt),(x+127/xt,y-72/yt),(x+135/xt,y-59/yt),
               (x+135/xt,y-52/yt),(x+127/xt,y-42/yt),(x+100/xt,y-26/yt),(x+80/xt,y-17/yt),(x+60/xt,y-11/yt),(x+40/xt,y-8/yt),(x+20/xt,y-4/yt),(x+5/xt,y-3/yt),
               (x-10/xt,y-4/yt),(x-30/xt,y-6/yt),(x-50/xt,y-11/yt),(x-70/xt,y-19/yt),(x-90/xt,y-25/yt),(x-110/xt,y-36/yt),(x-122/xt,y-43/yt),
               (x-131/xt,y-64/yt),]#510 542
    pygame.draw.polygon(screen,(255,0,0),pointhat1)
    pygame.draw.polygon(screen,(255,255,255),pointhat2)
    pygame.draw.circle(screen,(255,255,255),(x-145/xt,y-116/yt),2)

class yezi:
    def __init__(self,low,hig,cx):
        #self.life=500
        if random.random()<0.05:
            self.color=(255, 215, 0)#颜色一
            self.state=0
        else:
            self.color=((255, 182, 193))
            if random.random()<0.05:
                self.state=1
            else:
                self.state=0
        self.target=random.randint(int(hig)+5,int(hig)+16)
        self.y=random.randint(int(low),int(hig))
        self.x=random.randint(int(cx-math.fabs((math.fabs(self.y-low))*(50/122))),int(cx+math.fabs((math.fabs(self.y-low))*(50/122))))
        if self.state:
            self.life=(self.y-low)*10*2
        else:
            self.life=(self.y-low)*10

    def update(self):
        self.life-=1
        if self.life<=200 and self.life>100:
            self.color=(191,163,144)
        if self.life<=100 and self.life>40:
            self.color=(125,109,96)
        if self.life<=40 and self.life>0:
            self.color=(64,54,48)
        if self.state and self.y<self.target:
            self.y+=0.1
        pygame.draw.circle(screen,self.color,(self.x,self.y),3)

    def is_dead(self):
        return self.life <= 0 

def shu1(x):
    y=0.075*x+500
    xt=4
    yt=3
    points=[(x+27/xt,y),(x+29/xt,y+2/yt),(x+31/xt,y+5/yt),(x+33/xt,y+7/yt),(x+35/xt,y+8/yt),(x+37/xt,y+9/yt),(x+39/xt,y+9/yt),
            (x+43/xt,y+9/yt),(x+45/xt,y+10/yt),(x+50/xt,y+10/yt),(x+50/xt,y+11/yt),(x+55/xt,y+11/yt),(x+57/xt,y+13/yt),(x+57/xt,y+15/yt),
            (x+58/xt,y+17/yt),(x+59/xt,y+18/yt),(x+61/xt,y+18/yt),(x+63/xt,y+18/yt),(x+65/xt,y+17/yt),(x+67/xt,y+16/yt),(x+70/xt,y+16/yt),
            (x+64/xt,y+20/yt),(x+58/xt,y+25/yt),(x+55/xt,y+27/yt),(x+39/xt,y+26/yt),(x+42/xt,y+36/yt),(x+41/xt,y+44/yt),(x+28/xt,y+42/yt),
            (x+28/xt,y+46/yt),(x+25/xt,y+49/yt),(x+18/xt,y+48/yt),(x+17/xt,y+47/yt),(x+15/xt,y+46/yt),(x+14/xt,y+44/yt),(x+12/xt,y+42/yt),
            (x+10/xt,y+40/yt),(x+1/xt,y+41/yt),(x,y+40/yt),(x-3/xt,y+38/yt),(x-4/xt,y+37/yt),(x-5/xt,y+36/yt),(x-7/xt,y+37/yt),
            (x-10/xt,y+39/yt),(x-12/xt,y+40/yt),(x-13/xt,y+41/yt),(x-15/xt,y+41/yt),(x-17/xt,y+40/yt),(x-20/xt,y+41/yt),(x-13/xt,y+41/yt),
            (x-22/xt,y+41/yt),(x-25/xt,y+41/yt),(x-27/xt,y+40/yt),(x-29/xt,y+40/yt),(x-31/xt,y+40/yt),
             (x-33/xt,y+38/yt),(x-34/xt,y+36/yt),(x-35/xt,y+32/yt),(x-36/xt,y+30/yt),(x-37/xt,y+27/yt),(x-39/xt,y+27/yt),(x-41/xt,y+27/yt),
             (x-42/xt,y+27/yt),(x-44/xt,y+27/yt),(x-46/xt,y+28/yt),(x-49/xt,y+29/yt),(x-52/xt,y+29/yt),(x-55/xt,y+29/yt),(x-58/xt,y+29/yt),
             (x-62/xt,y+30/yt),(x-65/xt,y+30/yt),(x-67/xt,y+30/yt),(x-70/xt,y+28/yt),(x-72/xt,y+27/yt),(x-74/xt,y+25/yt),(x-76/xt,y+26/yt),
             (x-78/xt,y+22/yt),(x-80/xt,y+22/yt),(x-80/xt,y+20/yt),(x-82/xt,y+17/yt),(x-71/xt,y+17/yt),(x-62/xt,y+16/yt),(x-56/xt,y+17/yt),
             (x-55/xt,y+18/yt),(x-53/xt,y+17/yt),(x-51/xt,y+18/yt),(x-49/xt,y+17/yt),(x-47/xt,y+17/yt),(x-45/xt,y+17/yt),(x-43/xt,y+16/yt),
             (x-41/xt,y+16/yt),(x-39/xt,y+12/yt),(x-38/xt,y+12/yt),(x-37/xt,y+11/yt),(x-35/xt,y+10/yt),(x-33/xt,y+10/yt),(x-33/xt,y+3/yt),
             (x-31/xt,y+2/yt),(x-29/xt,y),(x-1,y-120),(x+1,y-120)]
    area=[[(0),(x,y-155),(x+103/10+1,y-130-74/10),(x+10,0.075*(x+10)+500),(x-10,0.075*(x-10)+500),(x-103/10-1,y-130-73/10)],
          [(1),(x,y-155),(x-103/10-1,y-130-73/10),(x-10,0.075*(x-10)+500),(x-20,0.075*(x-20)+500),(x-103/10-2,y-130-73/10)],
          [(2),(x,y-155),(x-103/10-2,y-130-73/10),(x-20,0.075*(x-20)+500),(x-30,0.075*(x-30)+500),(x-103/10-3,y-130-73/10)],
          [(3),(x,y-147),(x-103/10-3,y-130-73/10),(x-30,0.075*(x-30)+500),(x-40,0.075*(x-40)+500),(x-103/10-4,y-130-73/10)],
          [(4),(x,y-147),(x-103/10-4,y-130-73/10),(x-40,0.075*(x-40)+500),(x-50,0.075*(x-50)+500),(x-103/10-5,y-130-73/10)],
          [(5),(x,y-147),(x-103/10-5,y-130-73/10),(x-50,0.075*(x-50)+500),(x-60,0.075*(x-60)+500),(x-103/10-6,y-130-73/10)],
          [(6),(x,y-147),(x-103/10-6,y-130-73/10),(x-60,0.075*(x-60)+500),(x-70,0.075*(x-70)+500),(x-103/10-7,y-130-73/10)],
          [(1),(x,y-147),(x+103/10+1,y-130-74/10),(x+10,0.075*(x+10)+500),(x+20,0.075*(x+20)+500),(x+103/10+2,y-130-74/10)],
          [(2),(x,y-147),(x+103/10+2,y-130-74/10),(x+20,0.075*(x+20)+500),(x+30,0.075*(x+30)+500),(x+103/10+3,y-130-74/10)],
          [(3),(x,y-147),(x+103/10+3,y-130-74/10),(x+30,0.075*(x+30)+500),(x+40,0.075*(x+40)+500),(x+103/10+4,y-130-74/10)],
          [(4),(x,y-147),(x+103/10+4,y-130-74/10),(x+40,0.075*(x+40)+500),(x+50,0.075*(x+50)+500),(x+103/10+5,y-130-74/10)],
          [(5),(x,y-147),(x+103/10+5,y-130-74/10),(x+50,0.075*(x+50)+500),(x+60,0.075*(x+60)+500),(x+103/10+6,y-130-74/10)],
          [(6),(x,y-147),(x+103/10+6,y-130-74/10),(x+60,0.075*(x+60)+500),(x+70,0.075*(x+70)+500),(x+103/10+7,y-130-74/10)],]
    for i in area:
        t=i.pop(0)
        pygame.draw.polygon(screen,(125-t*16,109-t*13,96-t*12),i)
    pygame.draw.polygon(screen,(255, 182, 193),points)#(255, 182, 193)(255, 153, 204)
    global partice
    if len(partice)<600:
        partice.append(yezi(y-140,y-5,x))
    for part in partice:
        part.update()
        if part.is_dead():
            partice.remove(part)
    y-=130
    pointxing=[(x,y),(x-63/10,y+40/10),(x-41/10,y-30/10),(x-103/10,y-73/10),(x-24/10,y-75/10),(x,y-145/10),(x+24/10,y-75/10),(x+103/10,y-74/10),(x+41/10,y-29/10),(x+63/10,y+40/10),]
    pygame.draw.polygon(screen,(255, 182, 193),pointxing)

def xuerren(x):
    pygame.draw.line(screen,(140,130,120),(x,0.075*x+495),(x-15,0.075*x+482),2)
    pygame.draw.line(screen,(140,130,120),(x,0.075*x+495),(x+15,0.075*x+482),2)
    pygame.draw.circle(screen,(255,255,255),(x,0.075*x+495),10)
    pygame.draw.circle(screen,(255,255,255),(x,0.075*x+482),5)
    pygame.draw.line(screen,(255,0,0),(x-5,0.075*x+485),(x+5,0.075*x+485),3)
    y=0.075*x+500-18
    xt=30
    yt=25
    pointhat1=[(x-145/xt,y-116/yt),(x-96/xt,y-194/yt),(x-69/xt,y-211/yt),(x-56/xt,y-227/yt),(x-43/xt,y-239/yt),(x-31/xt,y-247/yt),(x-23/xt,y-252/yt),(x-10/xt,y-255/yt),
               (x,y-260/yt),(x+10/xt,y-248/yt),(x+20/xt,y-242/yt),(x+30/xt,y-232/yt),(x+40/xt,y-225/yt),(x+50/xt,y-208/yt),(x+70/xt,y-179/yt),(x+127/xt,y-72/yt),
               (x+100/xt,y-56/yt),(x+80/xt,y-47/yt),(x+60/xt,y-41/yt),(x+40/xt,y-38/yt),(x+20/xt,y-34/yt),(x+5/xt,y-33/yt),(x-10/xt,y-34/yt),
               (x-30/xt,y-36/yt),(x-50/xt,y-41/yt),(x-70/xt,y-49/yt),(x-90/xt,y-55/yt),(x-110/xt,y-66/yt),(x-122/xt,y-73/yt),(x-54/xt,y-151/yt),(x-7/xt,y-210/yt),
               (x-6/xt,y-217/yt),(x-13/xt,y-217/yt),(x-75/xt,y-172/yt),]
    pointhat2=[(x-122/xt,y-73/yt),(x-110/xt,y-66/yt),(x-90/xt,y-55/yt),(x-70/xt,y-49/yt),(x-50/xt,y-41/yt),(x-30/xt,y-36/yt),(x-10/xt,y-34/yt),
               (x+5/xt,y-33/yt),(x+20/xt,y-34/yt),(x+40/xt,y-38/yt),(x+60/xt,y-41/yt),(x+80/xt,y-47/yt),(x+100/xt,y-56/yt),(x+127/xt,y-72/yt),(x+135/xt,y-59/yt),
               (x+135/xt,y-52/yt),(x+127/xt,y-42/yt),(x+100/xt,y-26/yt),(x+80/xt,y-17/yt),(x+60/xt,y-11/yt),(x+40/xt,y-8/yt),(x+20/xt,y-4/yt),(x+5/xt,y-3/yt),
               (x-10/xt,y-4/yt),(x-30/xt,y-6/yt),(x-50/xt,y-11/yt),(x-70/xt,y-19/yt),(x-90/xt,y-25/yt),(x-110/xt,y-36/yt),(x-122/xt,y-43/yt),
               (x-131/xt,y-64/yt),]#510 542
    pygame.draw.polygon(screen,(255,0,0),pointhat1)
    pygame.draw.polygon(screen,(255,255,255),pointhat2)

def putbg():
    pygame.draw.line(screen,(255,255,255),(0,500),(800,560))
    pygame.draw.polygon(screen,(255,255,255),[(0,500),(800,560),
                                            (800,600),(0,600)])
    hum(480)
    hum(504)
    shu1(350)
    #shu(200)
    xuerren(200)
    xuerren(600)

def main():
    clock = pygame.time.Clock()
    fireworks = []
    running = True
    global a
    
    while running:
        screen.fill(BLACK)
        putfont("Merry Christmas",60,200,100,127, 107, 0)
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # 鼠标点击添加烟花
                firework = Firework()
                firework.x, firework.target_y = event.pos
                firework.sx=firework.x
                firework.y = HEIGHT
                fireworks.append(firework)
        # 随机添加新烟花
        if random.random() < 0.01 and len(fireworks)<5:  # 5%的几率每帧添加新烟花
            fireworks.append(Firework())
            
        # 更新和绘制烟花
        for firework in fireworks[:]:
            firework.update()
            firework.draw(screen)
            if firework.is_done():
                fireworks.remove(firework)

        putbg()        
        
        a+=1
        a%=61
        pygame.display.flip()
        clock.tick(60)
        
    pygame.quit()

if __name__ == "__main__":
    main()