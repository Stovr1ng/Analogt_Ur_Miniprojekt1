import pygame
import math
import time

#initialiser pygame
#mixer til lyd
pygame.mixer.pre_init(44100,-16,2,512)
pygame.init()
screen_size = (640, 480)
screen = pygame.display.set_mode(screen_size)
screen.fill((255, 255, 255))

#Til knapper
pygame.font.init()
FONT_KNAP=pygame.font.SysFont("Arial",14,bold=True)

BOMB_ARMED=pygame.font.SysFont("Arial",10,bold=True)

#til C4 lyd
tick_sound=pygame.mixer.Sound("C4_Beep.wav")
tick_sound.set_volume(0.3)
last_second=-1

start_position = (screen_size[0]/2, screen_size[1]/2)

#definer funktion for slut position 
def get_end_pos(length,vinkelgrader):
        radians=math.radians(vinkelgrader)
        x=start_position[0]+length*math.cos(radians)
        y=start_position[1]+length*math.sin(radians)
        return(int(x),int(y))



#indlæs billeder og skaler
csgobillede=pygame.image.load("csgologo.jpg")
CROP_SIDE=csgobillede.get_height()
x_start=(csgobillede.get_width()-CROP_SIDE)/2
y_start=0
crop_rect=(x_start,y_start,CROP_SIDE,CROP_SIDE)
cropped_surface=csgobillede.subsurface(crop_rect)
BILLED_STØRRELSE=280
final_image=pygame.transform.scale(cropped_surface,(BILLED_STØRRELSE,BILLED_STØRRELSE))

running=True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
             running=False

    screen.fill((0,0,0))


    pygame.draw.circle(screen, (255,255,255), start_position, 205, width=5)

    

    ##tegn timehakker
    #tegn stråler ud fra midten
    radius = 200
    for angle in range(0, 360, 30):
        end_offset = [radius*math.cos(math.radians(angle)), radius*math.sin(math.radians(angle))]
        end_position = (start_position[0]+end_offset[0], start_position[1]+end_offset[1])
        pygame.draw.line(screen, (255,255,255), start_position, end_position, 5)

    # slet starten af stråler ved at tegne sorte stråler ovenpå
    radius = 180
    for angle in range(0, 360, 30):
        end_offset = [radius*math.cos(math.radians(angle)), radius*math.sin(math.radians(angle))]
        end_position = (start_position[0]+end_offset[0], start_position[1]+end_offset[1])
        pygame.draw.line(screen, (0,0,0), start_position, end_position, 7)

    billede_rect=final_image.get_rect(center=start_position)
    screen.blit(final_image,billede_rect)

    ##tegn visere for timer, minutter og sekunder
    #definer sek,min,time
    t=time.localtime()
    sekunder=t.tm_sec
    minutter=t.tm_min
    timer=t.tm_hour
    
    #viserlængder til get_end_pos
    sekund_length=190
    minut_length=150
    time_length=100

    #vinkel + det løse til get_end_pos
    sekund_vinkel = ((sekunder * 6) + 270)
    minut_vinkel = ((minutter * 6) + (sekunder * 0.1) + 270)
    time_vinkel = (((timer % 12) * 30) + (minutter * 0.5) + 270) 
    
    #længde + vinkel = vektor til punkt for viser

    #sekundviser
    sekund_pos=get_end_pos(sekund_length,sekund_vinkel)
    pygame.draw.line(screen,(255,0,0),start_position,sekund_pos,3)
    
    #minutviser
    minut_pos=get_end_pos(minut_length,minut_vinkel)
    pygame.draw.line(screen,(150,150,150),start_position,minut_pos,5)

    #timeviser
    time_pos=get_end_pos(time_length,time_vinkel)
    pygame.draw.line(screen,(150,150,150),start_position,time_pos,5)


    #---BOMBE---

    #Bombens 4 hjørner
    BLCorner=screen_size[0]/2+200,screen_size[1]/2-100
    BRCorner=screen_size[0]/2+300,screen_size[1]/2-100
    TLCorner=screen_size[0]/2+200,screen_size[1]/2-230
    TRCorner=screen_size[0]/2+300,screen_size[1]/2-230

    #bombe frame
    pygame.draw.line(screen,(255,255,255),BRCorner,BLCorner,3)
    pygame.draw.line(screen,(255,255,255),TLCorner,TRCorner,3)
    pygame.draw.line(screen,(255,255,255),BLCorner,TLCorner,3)
    pygame.draw.line(screen,(255,255,255),BRCorner,TRCorner,3)

    #
    #timer adskiller
    Ltimerline=TLCorner[0],TLCorner[1]+40
    Rtimerline=TRCorner[0],TLCorner[1]+40
    pygame.draw.line(screen,(255,255,255),Ltimerline,Rtimerline,3)

    #numpad 
    TLnumpad=Ltimerline[0]+20,Ltimerline[1]+10
    TRnumpad=Rtimerline[0]-20,Rtimerline[1]+10
    BLnumpad=BLCorner[0]+20,BRCorner[1]-15
    BRnumpad=BRCorner[0]-20,BRCorner[1]-15

    pygame.draw.line(screen,(255,255,255),TLnumpad,TRnumpad,3)
    pygame.draw.line(screen,(255,255,255),BLnumpad,BRnumpad,3)
    pygame.draw.line(screen,(255,255,255),BRnumpad,TRnumpad,3)
    pygame.draw.line(screen,(255,255,255),BLnumpad,TLnumpad,3)

    #numpadindeling til 3x4 knapper

    #horisontale linjer
    knaplinjetop1=(((TRnumpad[0]-TLnumpad[0])/3)+TLnumpad[0],TRnumpad[1])
    knaplinjebund1=(((BRnumpad[0]-BLnumpad[0])/3)+BLnumpad[0],BRnumpad[1])

    knaplinjetop2=(((TRnumpad[0]-TLnumpad[0])*2/3)+TLnumpad[0],TRnumpad[1])
    knaplinjebund2=(((BRnumpad[0]-BLnumpad[0])*2/3)+BLnumpad[0],BRnumpad[1])

    pygame.draw.line(screen,(255,255,255),knaplinjetop1,knaplinjebund1,2)
    pygame.draw.line(screen,(255,255,255),knaplinjetop2,knaplinjebund2,2)

    #vertical linjer

    knaplinjeL1=(TLnumpad[0],(((BLnumpad[1]-TLnumpad[1])/4)+TLnumpad[1]))
    knaplinjeR1=(BRnumpad[0],(((BRnumpad[1]-TRnumpad[1])/4)+TRnumpad[1]))

    knaplinjeL2=(TLnumpad[0],(((BLnumpad[1]-TLnumpad[1])*2/4)+TLnumpad[1]))
    knaplinjeR2=(BRnumpad[0],(((BRnumpad[1]-TRnumpad[1])*2/4)+TRnumpad[1]))

    knaplinjeL3=(TLnumpad[0],(((BLnumpad[1]-TLnumpad[1])*3/4)+TLnumpad[1]))
    knaplinjeR3=(BRnumpad[0],(((BRnumpad[1]-TRnumpad[1])*3/4)+TRnumpad[1]))

  
    pygame.draw.line(screen,(255,255,255),knaplinjeL1,knaplinjeR1,2)
    pygame.draw.line(screen,(255,255,255),knaplinjeL2,knaplinjeR2,2)
    pygame.draw.line(screen,(255,255,255),knaplinjeL3,knaplinjeR3,2)

    #Tal/symboler til bombe
    
    # --- CENTERPOSITIONER ---

    # X-positioner (Knap 1, 4, 7, *)
    X_COL_1 = (TLnumpad[0] + knaplinjetop1[0]) / 2 
    # X-positioner (Knap 2, 5, 8, 0)
    X_COL_2 = (knaplinjetop1[0] + knaplinjetop2[0]) / 2
    # X-positioner (Knap 3, 6, 9, #)
    X_COL_3 = (knaplinjetop2[0] + TRnumpad[0]) / 2

    # Y-positioner
    Y_ROW_1 = (TLnumpad[1] + knaplinjeL1[1]) / 2     # Række 1 (Knap 1, 2, 3)
    Y_ROW_2 = (knaplinjeL1[1] + knaplinjeL2[1]) / 2  # Række 2 (Knap 4, 5, 6)
    Y_ROW_3 = (knaplinjeL2[1] + knaplinjeL3[1]) / 2  # Række 3 (Knap 7, 8, 9)
    Y_ROW_4 = (knaplinjeL3[1] + BLnumpad[1]) / 2     # Række 4 (Knap *, 0, #)


    # Kombiner de 12 positioner og deres tilsvarende tal/symboler i rækkefølge
    KNAP_DATA = [
        # Række 1: 1, 2, 3
        ("1", (X_COL_1, Y_ROW_1)), ("2", (X_COL_2, Y_ROW_1)), ("3", (X_COL_3, Y_ROW_1)),
        # Række 2: 4, 5, 6
        ("4", (X_COL_1, Y_ROW_2)), ("5", (X_COL_2, Y_ROW_2)), ("6", (X_COL_3, Y_ROW_2)),
        # Række 3: 7, 8, 9
        ("7", (X_COL_1, Y_ROW_3)), ("8", (X_COL_2, Y_ROW_3)), ("9", (X_COL_3, Y_ROW_3)),
        # Række 4: *, 0, #
        ("*", (X_COL_1, Y_ROW_4)), ("0", (X_COL_2, Y_ROW_4)), ("#", (X_COL_3, Y_ROW_4)),
        ]


    # TEGN KNAPPERNE MED LOOP 
    for tal, center_pos in KNAP_DATA:

        text_surface = FONT_KNAP.render(tal, True, (255, 255, 255))
        positiontext = text_surface.get_rect(center=center_pos)
        screen.blit(text_surface, positiontext)
    
    #blinkende lampe+text
    armed_text=BOMB_ARMED.render("BOMB ARMED",True,(255,255,255))
    armed_positionX=(TLCorner[0]+TRCorner[0])/2+5
    armed_positionY=(TRCorner[1]+Ltimerline[1])/2
    armed_center=(armed_positionX,armed_positionY)
    armed_rect=armed_text.get_rect(center=armed_center)

    #blinkende lampe
    lampe=(TLnumpad[0]+TLCorner[0])/2,(TLCorner[1]+Ltimerline[1])/2
    if sekunder%2==0:
        pygame.draw.circle(screen,(255,0,0),lampe,5)
        #text
        screen.blit(armed_text, armed_rect)
    else:
        armed_text=BOMB_ARMED.render("BOMB ARMED",True,(50,50,50))
        pygame.draw.circle(screen,(50,50,50),lampe,5)
        #text
        screen.blit(armed_text, armed_rect)

    if sekunder!=last_second:
         tick_sound.play()    
    
    #opdater last_second
    last_second=sekunder

    # opdater skærmen
    pygame.display.flip()

    

#running = false 
pygame.quit()
exit()