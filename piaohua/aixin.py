import pygame
import random
import sys

# 初始化
pygame.init()

# 屏幕设置
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("爱心满屏飘 ❤️")

# 颜色
PINK = (255, 181, 197)
RED = (255, 60, 60)
WHITE = (255, 255, 255)
BG_COLOR = (25, 25, 25)

# ===================== 修复字体问题 =====================
# 通用兼容写法，Windows / Mac / Linux 都能直接运行
font =pygame.font.Font("res\\FZSTK.ttf",30)
# ========================================================

# 飘落文字列表（可改成你自己的话）
TEXT_OPTIONS = [
    # 1. 温柔短句
    "我爱你", "我喜欢你", "想你", "念你",
    "遇见你真好", "有你很幸福", "满心欢喜",
    "温柔只给你", "偏爱都给你", "心动是你",

    # 2. 深情告白
    "余生都是你", "未来皆可期", "爱你不止今天",
    "岁岁皆平安", "年年都有你", "慢慢是最好",
    "长久是我们", "以爱之名", "共度余生",

    # 3. 高级浪漫
    "浪漫至死不渝", "温柔永远臣服",
    "世间万物皆苦，你是唯一甜",
    "风很温柔，你很特别",
    "星光璀璨，不及你半分",
    "山河万里，我只喜欢你",

    # 4. 甜蜜宠溺
    "宝贝", "乖乖", "宝宝", "亲爱的",
    "我的偏爱", "我的例外", "我的唯一",
    "永远爱你", "一直陪你", "永不分离",

    # 5. 英文浪漫
    "I LOVE YOU", "Forever", "Only you",
    "My love", "Sweet heart", "Lucky to have you"
]

# 爱心粒子类
class Heart:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(-20, HEIGHT)
        self.speed = random.uniform(0.5, 2)
        self.size = random.randint(8, 16)
        self.color = random.choice([RED, PINK, (255,100,100)])

    def fall(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = random.randint(-50, -10)
            self.x = random.randint(0, WIDTH)

    def draw(self):
        # 画爱心（两个圆 + 三角形）
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.size)
        pygame.draw.circle(screen, self.color, (self.x + self.size, self.y), self.size)
        pygame.draw.polygon(screen, self.color, [
            (self.x - self.size//2, self.y + self.size//2),
            (self.x + self.size + self.size//2, self.y + self.size//2),
            (self.x + self.size//2, self.y + self.size * 1.8)
        ])

# 文字粒子类
class FallingText:
    def __init__(self):
        self.text = random.choice(TEXT_OPTIONS)
        self.x = random.randint(0, WIDTH - 100)
        self.y = random.randint(-100, -10)
        self.speed = random.uniform(0.8, 2.2)
        self.color = random.choice([WHITE, PINK, RED])

    def fall(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = random.randint(-100, -10)
            self.x = random.randint(0, WIDTH - 100)
            self.text = random.choice(TEXT_OPTIONS)

    def draw(self):
        surf = font.render(self.text, True, self.color)
        screen.blit(surf, (self.x, self.y))

# 生成一批粒子
hearts = [Heart() for _ in range(30)]
texts = [FallingText() for _ in range(15)]

# 主循环
clock = pygame.time.Clock()
running = True

while running:
    screen.fill(BG_COLOR)

    # 事件
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 更新并绘制
    for h in hearts:
        h.fall()
        h.draw()

    for t in texts:
        t.fall()
        t.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()