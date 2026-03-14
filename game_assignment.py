"""
컴퓨팅사고와 SW코딩 과제

2022312894 김재원
2022310579 노재원
2022314639 서성민
2022310655 주현상
"""



from ctypes.wintypes import SC_HANDLE
import pygame, sys, random, os, time, math
from pygame.locals import * # pygame의 함수들을 한 번에 준비
from playsound import playsound
##############################################################
# 기본 초기화 (반드시 해야 하는 것들)
pygame.init()
pygame.mixer.init(buffer = 128) # 버퍼사이즈 조절

# 화면 크기 설정
screen_width = 1000 # 가로 크기
screen_height = 700 # 세로 크기
screen = pygame.display.set_mode((screen_width, screen_height))

# 화면 타이틀 설정
pygame.display.set_caption("벽사이로 막 가")

# FPS
clock = pygame.time.Clock()

last_badguy_spawn_time = 0

##############################################################

# 사용자 게임 초기화 (배경 화면, 게임 이미지, 좌표, 속도, 폰트 등)
current_path = os.path.dirname(__file__) # 현재 파일의 위치 반환
j_image_path = os.path.join(current_path, "j_images") # images 폴더 위치 반환
j_sound_path = os.path.join(current_path, "j_sounds") # sound 폴더 위치 반환

n_image_path = os.path.join(current_path, "space_invaders") # images 폴더 위치 반환
n_sound_path = os.path.join(current_path, "space_invaders") # sounds 폴더 위치 반환

s_image_path = os.path.join(current_path, "s_images") # images 폴더 위치 반환
s_sound_path = os.path.join(current_path, "s_sounds") # sound 폴더 위치 반환

k_image_path = os.path.join(current_path, "k_images") # images 폴더 위치 반환
k_sound_path = os.path.join(current_path, "k_sounds") # sounds 폴더 위치 반환

############# 이미지 ###################################
####### 주현상 #######
# 배경 이미지
start_background = pygame.image.load(os.path.join(j_image_path, "start_background.png"))
j_background = pygame.image.load(os.path.join(j_image_path, "j_background.png"))
score_board = pygame.image.load(os.path.join(j_image_path, "score_board.png"))

# 위치 표시
num_1 = pygame.image.load(os.path.join(j_image_path, "num_1.png"))
num_2 = pygame.image.load(os.path.join(j_image_path, "num_2.png"))
num_3 = pygame.image.load(os.path.join(j_image_path, "num_3.png"))
num_4 = pygame.image.load(os.path.join(j_image_path, "num_4.png"))
num_5 = pygame.image.load(os.path.join(j_image_path, "num_5.png"))
num_6 = pygame.image.load(os.path.join(j_image_path, "num_6.png"))
num_7 = pygame.image.load(os.path.join(j_image_path, "num_7.png"))
num_8 = pygame.image.load(os.path.join(j_image_path, "num_8.png"))
num_9 = pygame.image.load(os.path.join(j_image_path, "num_9.png"))
num_0 = pygame.image.load(os.path.join(j_image_path, "num_0.png"))


# 폰트
game_font = pygame.font.Font(None, 100)

# 시작 시간
start_ticks = pygame.time.get_ticks()

# 시계
font = pygame.font.Font(None, 40)
font_color = pygame.Color('black')
timer_start = True
passed_time = 0


# 캐릭터 이미지
avoider = pygame.image.load(os.path.join(j_image_path, "avoider.png"))
avoider_size = avoider.get_rect().size
avoider_width = avoider_size[0]
avoider_height = avoider_size[1]
avoider_x_pos = 110
avoider_y_pos = 670

# 레벨 설정
total_score = 0
total_level = 0
total_level_list = [10, 20, 40, 80, 160, 320, 400 ,500 ,600]
wall_count = 9 # 벽의 개수는 9개

# 게임 끝났을 때 나오는 메시지
game_result = None

# 내려오는 벽 설정
wall_list = list()
class wall_class:
    global total_score

    wall_image = pygame.image.load(os.path.join(j_image_path, "wall_piece.png"))
    wall_size = wall_image.get_rect().size
    wall_width = wall_size[0]
    wall_height = wall_size[1]
    wall_speed = 0 # 정수 값으로 선언
    wall_y_pos = 0 # 정수 값으로 선언
    wall_x_pos = 0 # 정수 값으로 선언
    wall_spawn = None # 여기서 지정 안 하는 변수

    wall_rect = wall_image.get_rect()
    wall_rect.left = wall_x_pos
    wall_rect.top = wall_y_pos

    def __init__(self):
        #벽 생성 장소
        self.wall_spawn = random.choice([0, 1, 2, 3, 4, 5, 6, 7, 8 ,9])
        #벽 속도 지정 (랜덤)
        self.wall_speed = random.choice([10.0, 13, 16.0, 19, 21])


        if self.wall_spawn == 0:
            self.wall_x_pos = 100
            self.wall_y_pos = 0
        elif self.wall_spawn == 1:
            self.wall_x_pos = 180
            self.wall_y_pos = 0
        elif self.wall_spawn == 2:
            self.wall_x_pos = 260
            self.wall_y_pos = 0
        elif self.wall_spawn == 3:
            self.wall_x_pos = 340
            self.wall_y_pos = 0
        elif self.wall_spawn == 4:
            self.wall_x_pos = 420
            self.wall_y_pos = 0
        elif self.wall_spawn == 5:
            self.wall_x_pos = 500
            self.wall_y_pos = 0
        elif self.wall_spawn == 6:
            self.wall_x_pos = 580
            self.wall_y_pos = 0
        elif self.wall_spawn == 7:
            self.wall_x_pos = 660
            self.wall_y_pos = 0
        elif self.wall_spawn == 8:
            self.wall_x_pos = 740
            self.wall_y_pos = 0
        elif self.wall_spawn == 9:
            self.wall_x_pos = 820
            self.wall_y_pos = 0


    # 벽이 움직이는 방향
    def wall_move(self):
        self.wall_y_pos += self.wall_speed
        global total_score

        def score_boundary():
            if self.wall_y_pos > screen_height + 30:
                return True


        if score_boundary():
            wall_list.remove(self)
            total_score += 1

    # 벽 rect값 실시간 업데이트
    def wall_coll(self):
        self.wall_rect = self.wall_image.get_rect()
        self.wall_rect.left = self.wall_x_pos
        self.wall_rect.top = self.wall_y_pos

# 배경 음악
pygame.mixer.init()
pygame.mixer.music.load(os.path.join(j_sound_path, 'Erik Lund - Summertime.mp3'))

# 효과음
clash = pygame.mixer.Sound(os.path.join(j_sound_path, "hey.wav"))
clear_sound = pygame.mixer.Sound(os.path.join(j_sound_path, "nice-work.wav"))

############################ 우주 침공 디팬스 - 노재원 ##############################
badguy_image = pygame.image.load(os.path.join(n_image_path, "badguy.png")).convert() #적 이미지 가져오기
fighter_image = pygame.image.load(os.path.join(n_image_path, "fighter.png")).convert() # 캐릭터 이미지 가져오기
missile_image = pygame.image.load(os.path.join(n_image_path, "missile.png")).convert() # 미사일 이미지 가져오기
start_image = pygame.image.load(os.path.join(n_image_path, "start.png")).convert() #적 이미지 가져오기
gameover_image = pygame.image.load(os.path.join(n_image_path, "gameover.png")).convert() # 게임 오버 이미지 가져오기
badguy_image.set_colorkey((0, 0, 0)) # set_colorkey() -> 특정 색 투명화 함수
fighter_image.set_colorkey((255, 255, 255))
missile_image.set_colorkey((255, 255, 255))

fire_sound = pygame.mixer.Sound(os.path.join(n_sound_path, "bubble.wav"))
hit_sound = pygame.mixer.Sound(os.path.join(n_sound_path,"hit.wav"))
bgm_sound = pygame.mixer.Sound(os.path.join(n_sound_path, "bgm.mp3"))
bgm_sound.set_volume(1.0)
coin_sound = pygame.mixer.Sound(os.path.join(n_sound_path,"coin.wav"))

# 사운드 채널
ch0 = pygame.mixer.Channel(0)

# 파라미터
score = 0 # 점수
shots = 0 # 발사 횟수
hits = 0 # 적중 횟수
misses = 0 # 미스 횟수

# 폰트
font = pygame.font.SysFont('더페이스샵잉크립퀴드체', 30, False, True)
font_restart = pygame.font.SysFont('더페이스샵잉크립퀴드체', 30, False, True)
result_font = pygame.font.SysFont('더페이스샵잉크립퀴드체', 30, False, True)
#############################################################################################################
class Badguy:
    def __init__(self):
        self.x = random.randint(0, 570)
        self.y = -100
        self.dy = random.randint(2, 6) # move()의 주석 부분처럼 dy를 정의할 수 있지만, 처음 __init__()에서 self.dy를 정의해 적들마다 dy를 갖게 함
        self.dx = random.choice((-1, 1))*self.dy # -1 또는 1 중 임의의 값을 선택 후 self.dy와 곱셈

    def move(self):
        #dy= 0 # 초기 dy값을 정의해주지 않은 채 다음 코드에서 1씩 증가시킬 수 없으므로 초기값 0을 설정
        self.x += self.dx # 매 루프마다 오른쪽으로 3씩 이동
        self.dy += 0.1 # 가속도 조절
        self.y += self.dy

    def bounce(self): # 적이 벽에 부딪히면 튕기도록 설정
         if self.x < 0 or self.x > 570: 
            self.dx *= -1

    def draw(self): # 적 이미지 생성
        screen.blit(badguy_image, (self.x, self.y))

    def off_screen(self): # 바닥에 떨어진 적 감지
        return self.y > 640

    def touching(self, missile):
        return (self.x + 35 - missile.x) ** 2 + (self.y + 22 - missile.y) ** 2 < 1225 # **은 제곱

    def score(self):
        global score # global을 붙이면 클래스나 함수 밖에서도 변수를 검색
        score += 100

class Fighter:
    def __init__(self):
        self.x = 320
        self.y = 570
        self.dir = 0

    def turn(self):
        if pressed_keys[K_z] and self.dir < 90:
            self.dir += 1

        if pressed_keys[K_x] and self.dir > -90:
            self.dir -= 1

    def move(self):
        if pressed_keys[K_LEFT] and self.x > 0:
            self.x -= 6
        if pressed_keys[K_RIGHT] and self.x < 540: # 캐릭터의 너비가 100이므로 (self.x < 540)까지만 이동
            self.x += 6
    
    def draw(self):
        rotated = pygame.transform.rotate(fighter_image, self.dir)
        screen.blit(rotated, (self.x + fighter_image.get_width() / 2 - rotated.get_width() / 2, self.y + fighter_image.get_height() / 2 - rotated.get_height() / 2))
    
    def fire(self):
        global shots
        shots += 1 # shots 증가
        missiles.append(Missile(self.x + fighter_image.get_width() / 2, self.y + fighter_image.get_height() / 2, self.dir))

    def hit_by(self, badguy):
        return(
            badguy.y > 546 and # 캐릭터의 y 좌표가 591, 적의 높이가 45이므로 적과 캐릭터가 닿으려면 적의 y좌표가 (591-45=546)보다는 커야 함
            badguy.x > self.x - 70 and # 적이 캐릭터의 왼쪽에 있을 경우 간격이 적의 너비인 70보다 작으면 충돌
            badguy.x < self.x + 100 # 적이 캐릭터의 오른쪽에 있을 경우 간격이 캐릭터의 너비인 100보다 작으면 충돌
        )

class Missile:
    def __init__(self, x, y, dir):
        self.x = x - math.sin(math.radians(dir)) * 60
        self.y = y - math.cos(math.radians(dir)) * 60
        self.dx = -math.sin(math.radians(dir)) * 10
        self.dy = -math.cos(math.radians(dir)) * 10
        self.dir = dir
    
    def move(self):
        self.x += self.dx
        self.y += self.dy
    
    def off_screen(self): # draw() 부분에서 그린 missle의 길이가 8이므로 missle이 화면을 벗어났을 때(self.y < -8) 참값을 return
        return self.y < -8
    
    def draw(self):
        # pygame.draw.line(screen, (255, 0, 0), (self.x, self.y), (self.x, self.y + 8), 1) # 다음줄에서 missile_image를 사용하기 때문에 line을 그릴 필요가 없음
        # screen.blit(missile_image, (self.x - 4, self.y)) # 미사일의 너비가 8이므로, 캐릭터의 한 가운데에서 생성되도록 하기 위해 (self.x - 4)
        # pygame.draw.line(screen, (255, 0, 0), (self.x, self.y), (self.x - self.dx, self.y - self.dy), 1)
        rotated = pygame.transform.rotate(missile_image, self.dir)
        screen.blit(rotated, (self.x - 4, self.y))

badguys = [] # 리스트 추가
fighter = Fighter()
missiles = []

########################## 짱구 - 서성민 #############################

# 이미지
size = [620, 800]
s_background = pygame.image.load(os.path.join(s_image_path, "s_background.png" ))
# 소리
s_sound = pygame.mixer.Sound(os.path.join(s_sound_path,'Crayon Shin_chan music.MP3'))

BLACK = (0,0,0)
score = 0

def increase_score():
    global score
    score += 1    

####################### 강아지 뼈다귀 먹이기 - 김재원 ##############
#기초 설정
game_score = 0
text_score = 0

#사운드 설정
game_sound = pygame.mixer.Sound(os.path.join(k_sound_path, "backgroundsound.wav"))

#그림 불러오기
background = pygame.image.load(os.path.join(k_image_path, "background.png"))
land = pygame.image.load(os.path.join(k_image_path, "land.png"))
character = pygame.image.load(os.path.join(k_image_path, "dog.png"))
enemy = pygame.image.load(os.path.join(k_image_path, "bone.png"))

#이동할 좌표
to_x = 0
to_y = 0

#캐릭터 속도
character_speed = 1

############### 게임 실행 화면 ###############
running = True
g1_running = False
g2_running = False
g3_running = False
g4_running = False

########## 시작 화면 ###############
while running:
    dt = clock.tick(1000)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
        if event.type == pygame.KEYDOWN:
            if event.key == ord('1'):
                running = False
                g1_running = True
            if event.key == ord('2'):
                running = False
                g2_running = True
            if event.key == ord('3'):
                running = False
                g3_running = True
            if event.key == ord('4'):
                running = False
                g4_running = True
        

    screen.blit(start_background, (0, 0))

    pygame.display.update()

############### 벽사이로 막가 실행 - 주현상 ####################

if g1_running == True:
    pygame.mixer.music.play()

while g1_running:
    dt = clock.tick(30)
    
    # 이벤트 처리 (키보드, 마우스 등)
    for event in pygame.event.get():
        # 강제로 닫았을 시 문구
        if event.type == pygame.QUIT:
            game_result = "What are you doing?!"
            pygame.mixer.music.stop()
            clash.play()
            g1_running = False 
        
        # 키 이벤트 - avoider위치 바꾸기
        if event.type == pygame.KEYDOWN: # 키 눌러졌는지 확인
            if event.key == ord('1'): # 키 1 눌렀을 때
                avoider_x_pos = 140 - (avoider_width/2)
            elif event.key == ord('2'): # 키 2 눌렀을 때
                avoider_x_pos = 220 - (avoider_width/2)
            elif event.key == ord('3'): # 키 3 눌렀을 때
                avoider_x_pos = 300 - (avoider_width/2)
            elif event.key == ord('4'): # 키 4 눌렀을 때
                avoider_x_pos = 380 - (avoider_width/2)
            elif event.key == ord('5'): # 키 5 눌렀을 때
                avoider_x_pos = 460 - (avoider_width/2)
            elif event.key == ord('6'): # 키 6 눌렀을 때5
                avoider_x_pos =540 - (avoider_width/2)
            elif event.key == ord('7'): # 키 7 눌렀을 때
                avoider_x_pos = 620 - (avoider_width/2)
            elif event.key == ord('8'): # 키 8 눌렀을 때
                avoider_x_pos = 700 - (avoider_width/2)
            elif event.key == ord('9'): # 키 9 눌렀을 때
                avoider_x_pos = 780 - (avoider_width/2)
            elif event.key == ord('0'): # 키 0 눌렀을 때
                avoider_x_pos = 860 - (avoider_width/2)
     

    # 벽 생성
    if total_score >= total_level_list[total_level]: # 레벨리스트에 있는 점수보다 플레이어가 얻은 점수가 더 많을 경우
        total_level += 1 # 레벨 1추가 -> 벽 개수도 레벨에 따라 추가
    
    if total_level + wall_count >= len(wall_list):
        wall_list.append(wall_class()) # 벽리스트에 벽 한 개 더 추가함
    
    # 게임 승리 조건 - 스코어 600점 넘었을 시
    if total_score >= 600:
        game_result = "Great Job!! You Good!!"
        pygame.mixer.music.stop()
        clear_sound.play()
        g1_running = False


    ######## 충돌 처리 ########
    # 플레이어 렉트 설정
    avoider_rect = avoider.get_rect()
    avoider_rect.left = avoider_x_pos
    avoider_rect.top = avoider_y_pos    

    # 벽과 플레이어 충돌
    for i in wall_list: 
        i.wall_coll()
        if avoider_rect.colliderect(i.wall_rect) :
            game_result = "Bad... Try again!"
            pygame.mixer.music.stop()
            clash.play()
            g1_running = False
   

############### [화면에 그리기] ###################

    # 배경화면 + 위치 표시 + 캐릭터
    screen.blit(j_background, (0, 0))
    
    screen.blit(num_1, (100, 660))
    screen.blit(num_2, (180, 660))
    screen.blit(num_3, (260, 660))
    screen.blit(num_4, (340, 660))
    screen.blit(num_5, (420, 660))
    screen.blit(num_6, (500, 660))
    screen.blit(num_7, (580, 660))
    screen.blit(num_8, (660, 660))
    screen.blit(num_9, (740, 660))
    screen.blit(num_0, (820, 660))

    screen.blit(avoider, (avoider_x_pos, 670))

    # 벽 객체 하나하나 움직임 및 이미지 나타내기
    for i in wall_list:
        i.wall_move()
        screen.blit(i.wall_image, (i.wall_x_pos, i.wall_y_pos))
    
    # 점수판 배경
    screen.blit(score_board, (0, 0))

    # 경과 시간 계산 및 그리기
    start_ticks == start_ticks # start_ticks 고정
    elapsed_time = (pygame.time.get_ticks() - start_ticks) / 1000 # ms -> s, 게임 시작 후 시간 재기
    timer = game_font.render("TIME : {}s".format(int(elapsed_time)), True, (255, 255, 255))
    screen.blit(timer, (10, 20)) # 타이머 그리기

    # 점수 표시
    score = font.render(" Score : {}".format(str(int(total_score))), True, (255, 255, 255))
    screen.blit(score, (470, 0))

    # 게임 오버 메시지 - *게임 종료 방법에 따라 다르게 설정하기*
    msg = game_font.render(game_result, True, (255, 255, 0)) # 노란색
    msg_rect = msg.get_rect(center=(int(screen_width/2), int(screen_height/2)))
    screen.blit(msg, msg_rect)


    pygame.display.update()

##################### 우주 침공 디펜스 실행 - 노재원 #################

while g2_running:
    screen_width = 640
    screen_height = 650
    screen = pygame.display.set_mode((screen_width, screen_height))

    for event in pygame.event.get():
        if event.type == QUIT:
            sys.exit()

    screen.blit(start_image, (0, 0))

    buttonrect = pygame.Rect(200, 430, 230, 180) # start 버튼 좌표 및 크기 설정
    if pygame.mouse.get_pressed()[0] and buttonrect.collidepoint(pygame.mouse.get_pos()):
        coin_sound.play()
        screen.fill((0, 0, 0))
    
        break
    
    pygame.display.update()

while g2_running:
    clock.tick(60)
    
    if not ch0.get_busy():
        ch0.play(bgm_sound)

    for event in pygame.event.get():
        if event.type == QUIT:
            sys.exit()
    
        if event.type == KEYDOWN and event.key == K_SPACE:
            fire_sound.play()
            fighter.fire()

    pressed_keys = pygame.key.get_pressed()
    
    screen.fill((0, 0, 0))

    fighter.turn()
    fighter.move()
    fighter.draw()

    if time.time() - last_badguy_spawn_time > 0.5: # time.time() -> 현재 시각
        badguys.append(Badguy())
        last_badguy_spawn_time = time.time()

    i = 0 # badyus에 대한 while loop
    while i < len(badguys):
        badguys[i].move()
        badguys[i].bounce()
        badguys[i].draw()

        if badguys[i].off_screen(): # 적이 화면을 벗어난다면
            del badguys[i]
            i -= 1

        i += 1
    
    i = 0 # missles에 대한 while loop
    while i < len(missiles):
        missiles[i].move()
        missiles[i].draw()

        if missiles[i].off_screen():
            del missiles[i]
            misses += 1 # misses 증가
            i -= 1

        i += 1

    i = 0 # 미사일 - 적 충돌에 대한 while loop
    while i < len(badguys): # 적 번호 i부터 시작
        j = 0
        while j < len(missiles): # 모든 적 i에 대해 모든 미사일 j과의 충돌을 감지
            if badguys[i].touching(missiles[j]): # 적과 missile이 충돌했다면 둘 다 삭제
                badguys[i].score() # score() 함수에 따라 점수 + 100
                hits += 1 # hit 증가
                coin_sound.play()
                del badguys[i]
                del missiles[j]
                i -= 1
                break
            j += 1

        i += 1

    screen.blit(font.render("Score :  " + str(score), True, (255, 255, 255)), (10, 10)) # blit()의 첫 번째 인자가 font.render(), 두 번째 인자가 위치인 (5, 5)인 것임

    for badguy in badguys:
        if fighter.hit_by(badguy): # hit_by 함수가 참값을 반환하면(적과 캐릭터가 충돌하면) while loop 안으로 진입
            bgm_sound.stop()
            hit_sound.play()
            screen.blit(gameover_image, (170, 170))

            screen.blit(result_font.render(str(shots), True, (255, 255, 255)), (266, 290))
            screen.blit(result_font.render(str(score), True, (255, 255, 255)), (266, 318))
            screen.blit(result_font.render(str(hits), True, (255, 255, 255)), (400, 290))
            screen.blit(result_font.render(str(misses), True, (255, 255, 255)), (400, 307))
            if shots == 0:
                screen.blit(result_font.render("--", True, (255, 255, 255)), (400, 327))
            else:
                screen.blit(result_font.render("{:.1f}%".format(100 * hits / shots), True, (255, 255, 255)), (400, 327)) # format()의 내용을 float 형태로 소수점 첫 자리(.1)까지 표시

            while 1:
                for event in pygame.event.get():
                    if event.type == QUIT:
                        sys.exit()
                pygame.display.update()

                txt = font_restart.render("Press Space to restart", True, (255, 255, 255)) # restart 문구 표시
                screen.blit(txt, (screen.get_width() * 1/2 , screen.get_height() * 3/4 - 30))

                pressed_keys = pygame.key.get_pressed() # while 루프 안에 들어왔으므로 pressed_key 체크를 다시 해줘야 함
                if pressed_keys[K_SPACE]: # space를 누를 경우 게임 재시작, 변수들을 전부 초기화
                    coin_sound.play()
                    score = 0 # 점수
                    shots = 0 # 발사 횟수
                    hits = 0 # 적중 횟수
                    misses = 0 # 미스 횟수
                    
                    i = 0
                    while i < len(badguys):
                        del badguys[i]
                    
                    fighter = Fighter()

                    break
            
                pygame.display.update()

    pygame.display.update()

############### 짱구 게임 실행 - 서성민 #############################

if g3_running == True:
    s_screen = pygame.display.set_mode(size)

def draw_score():
    font = pygame.font.SysFont("FixedSsy", 30, True, False)
    score_text = font.render("Score : " + str(score), True, BLACK)
    s_screen.blit(score_text, [10,10])

def Run_Game():
    legos = []

    lego_image = pygame.image.load(os.path.join(s_image_path,'lego.png'))
    lego_image = pygame.transform.scale(lego_image, (40, 40))

    for i in range(5):
        rect = pygame.Rect(lego_image.get_rect())
        rect.top = -50
        rect.left = random.randint(0, size[0])
        speed = random.randint(4, 10)
        legos.append({'rect': rect, 'speed': speed})

    shin_chan_image = pygame.image.load(os.path.join(s_image_path,'shin_chan.png'))
    shin_chan_image = pygame.transform.scale(shin_chan_image, (80, 80))
    shin_chan = pygame.Rect(shin_chan_image.get_rect())
    shin_chan.left = size[0] // 2 - shin_chan.width // 2
    shin_chan.top = size[1] - shin_chan.height
    shin_chan_Delta_x = 0
    shin_chan_Delta_y = 0

    global g3_running
    while g3_running:

        clock.tick(50)
        s_screen.blit(s_background, (0,0))
        s_sound.play(-1)


        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    shin_chan_Delta_x = -8
                elif event.key == pygame.K_RIGHT:
                    shin_chan_Delta_x = 8
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    shin_chan_Delta_x = 0
                elif event.key == pygame.K_RIGHT:
                    shin_chan_Delta_x = 0
            elif event.type == pygame.QUIT:
                g3_running = False
                break

        shin_chan.left += shin_chan_Delta_x

        if shin_chan.left < 0:
            shin_chan.left = 0
        elif shin_chan.left > size[0] - shin_chan.width:
            shin_chan.left = size[0] - shin_chan.width

        s_screen.blit(shin_chan_image, shin_chan)

        for lego in legos:
            lego['rect'].top += lego['speed']
            if lego['rect'].top > size[1]:
                legos.remove(lego)
                rect = pygame.Rect(lego_image.get_rect())
                rect.top = -50
                rect.left = random.randint(0, size[0])
                speed = random.randint(4, 10)
                legos.append({'rect': rect, 'speed': speed})
                increase_score()
                

        for lego in legos:
            if lego['rect'].colliderect(shin_chan):
                g3_running = False
            s_screen.blit(lego_image, lego['rect'])

        draw_score()                 

        pygame.display.update()


Run_Game()


################# 강아지 뼈다귀 먹이기 - 김재원 #####################
if g4_running == True:
    screen_width = 480
    screen_height = 640
    screen = pygame.display.set_mode((screen_width,screen_height))
    #캐릭터 설정
    character_size = character.get_rect().size 
    character_width = character_size[0]#가로크기
    character_height = character_size[1]#세로크기
    character_x_pos = (screen_width/2)-character_width/2 #화면가로의 절반크기에 해당하는 곳에 위치
    character_y_pos = screen_height - character_height #화면세로크기가장아래

    #먹이 설정
    enemy_size = enemy.get_rect().size
    enemy_width = enemy_size[0]#가로크기
    enemy_height = enemy_size[1]#세로크기
    enemy_x_pos = random.randint(0, screen_width - enemy_width) #화면가로의 절반크기에 해당하는 곳에 위치
    enemy_y_pos = 0 #화면세로크기가장아래

    #땅 설정
    land_size = land.get_rect().size 
    land_width = land_size[0]#가로크기
    land_height = land_size[1]#세로크기
    land_x_pos = (screen_width/2)-land_width/2 #화면가로의 절반크기에 해당하는 곳에 위치
    land_y_pos = screen_height - land_height #화면세로크기가장아래

while g4_running:
    
    pygame.display.set_caption("뼈다귀 먹기")

    game_sound.play() #사운드 실행


    dt = clock.tick(60)  #프레임 : 60
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            g4_running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                to_x -=character_speed
            if event.key == pygame.K_RIGHT:
                to_x += character_speed

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                to_x=0

    character_x_pos += to_x* dt
    enemy_y_pos += 10

    if character_x_pos <0:
        character_x_pos = 0
    elif character_x_pos > screen_width - character_width:
        character_x_pos = screen_width - character_width

    if  enemy_y_pos > screen_height :
        enemy_y_pos = 0
        enemy_x_pos = random.randint(0, screen_width - enemy_width)

    #rect정보 
    character_rect = character.get_rect()
    character_rect.left = character_x_pos
    character_rect.top = character_y_pos

    enemy_rect = enemy.get_rect()
    enemy_rect.left = enemy_x_pos
    enemy_rect.top = enemy_y_pos

    land_rect = land.get_rect()
    land_rect.left = land_x_pos
    land_rect.top = land_y_pos

    if enemy_rect.colliderect(land_rect) and not character_rect.colliderect(enemy_rect) : #먹이를 놓치면 게임종료
        g4_running = False

    if character_rect.colliderect(enemy_rect) : #먹이를 먹을 때마다 스코어에 1점 추가
        game_score += 1

    #스코어
    text_score = game_font.render("Score : {}".format(game_score), True, (0,0,0))
    
    #스크린에 객체 불러오기
    screen.blit(background,(0,0)) #배경 그리기
    screen.blit(land,(0,land_y_pos)) #땅 그리기
    screen.blit(character,(character_x_pos,character_y_pos)) #캐릭터 그리기
    screen.blit(enemy,(enemy_x_pos,enemy_y_pos)) #먹이 그리기
    screen.blit(text_score, (0,0)) #스코어 그리기

    pygame.display.update() #게임 화면 다시그리기

# 게임 끝난 후 3초 동안 결과화면 보여주기    
pygame.time.delay(3000)
pygame.quit()
