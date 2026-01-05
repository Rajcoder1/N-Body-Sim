import pygame, time
import sys
import random
import math
# Initialize Pygame
pygame.init()

# Set up the screen
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame Starter")
d=5000
y=1400
# Set up colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
p1=[d,d-y]

arr=[p1]
mass=[2*10**15+1]
speed=[[3,0]]

for i in range(50):
    for j in range(360):
        distance=300*random.random()+400
        v=18
        mass.append(10**9+int(random.random()*10**5))
        speed.append([math.cos(math.pi*((j+90+20)/180))*v,math.sin(math.pi*((j+90+20)/180))*v])
        
        arr.append([d+math.cos(math.pi*(j/180))*distance,d-y+math.sin(math.pi*(j/180))*distance])

#0-16
#0-12
# Main game loop
running = True

pre=time.time()
while running:
    # Event handling
    now=time.time()
    dt=now-pre
    pre=now
    for k in range(1):
        for i in range(len(arr)):
            for j in range(1):
                if i!=j:
                    #  print(arr[i])
                    hyp=((arr[i][0]-arr[j][0])**2+(arr[i][1]-arr[j][1])**2)
                    
                    force=(6.673*(10**-11)*mass[i]*mass[j])/hyp
                    
                    if arr[j][0]<arr[i][0]:
                        speed[i][0]-=((arr[i][0]-arr[j][0])**2/hyp)*force/mass[i]
                    else:
                        speed[i][0]+=((arr[i][0]-arr[j][0])**2/hyp)*force/mass[i]
                    if arr[j][1]<arr[i][1]:
                        speed[i][1]-=((arr[i][1]-arr[j][1])**2/hyp)*force/mass[i]
                    else:
                        speed[i][1]+=((arr[i][1]-arr[j][1])**2/hyp)*force/mass[i]   
        screen.fill(BLACK)
        for i in range(len(arr)):
            arr[i][0]+=speed[i][0]#*dt
            arr[i][1]+=speed[i][1]#*dt
            
        # print(arr[i][2],arr[i][3])
        
    for i in range(len(arr)):
        size=1
        if mass[i]>10**15:
            size=10
        pygame.draw.ellipse(screen, WHITE, pygame.Rect((arr[i][0]-10)/10,(arr[i][1]-10)/10,size,size))
      


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the screen
    

    # Draw here

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
