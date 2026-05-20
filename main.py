#custom audio player firmware front end
#dakota deets 5/17/26

#set true if modifiying in vscode
devMode = True

import pygame
import time


# pygame setup
pygame.init()
screen = pygame.display.set_mode((480, 320)) #set to led display dimensions 
pygame.mouse.set_visible(False)
clock = pygame.time.Clock()
running = True

#load imprtant assets
splash = pygame.image.load("images/splash.png")


#classes

#a playlist is a list of filenames in order saved and read line by line 
#with the purpose of constructing the song queue on the spot
class playlist(): 
    name = ""
    songs = []

    def __init__(self, name):
        self.name = name

    def addSong(fileName):
        self.songs.append(fileName)

    def removeSong(fileName):
        self.songs.remove(fileName)



class queue():
    songs = []


    #songs is a list of strings of filenames
    def __init__(self, songs):
        self.songs = songs





class player():
    currentSong = ""

    currentSongTitle = ""
    currentSongAlbum = ""
    curentSongArtist = ""
    
    currentSongAlbumArt = ""

    q = queue([])

    def setSong(fileName):
        currentSong = fileName


    #def playCurrentSong():








#funcs
def splashScreen():
    #screen.fill((0, 0, 0))  
    for alpha in range(0, 255, 5):
        splash.set_alpha(alpha)
        screen.blit(splash, (0, 0))
        pygame.display.flip()
        pygame.time.delay(100)

splashScreen()  

#this is the main software loop
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window

    if(devMode == True):
        screen = pygame.display.set_mode((480, 320))
    else:
        screen = pygame.display.set_mode((480, 320)) #TODO  add full screen property
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
      
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()