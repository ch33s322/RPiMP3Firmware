#custom audio player firmware front end
#dakota deets 5/17/26

#set true if modifiying in vscode
devMode = True

import pygame
import time
import io

from mutagen.mp3 import MP3
from mutagen.id3 import ID3
from PIL import Image


# pygame setup
pygame.init()
pygame.font.init()
appFont = pygame.font.SysFont('Comic Sans MS', 30)


if(devMode == True):
    screen = pygame.display.set_mode((480, 320))
else:
    screen = pygame.display.set_mode((480, 320)) #TODO  add full screen property

pygame.mouse.set_visible(False)
clock = pygame.time.Clock()
running = True


#global params

musicDirectory = "music/"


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



class player():
    SONG_END = pygame.USEREVENT + 1
    currentIndex = 0

    currentSongTitle = appFont.render('Title', False, (255, 255, 255))
    currentSongAlbum = appFont.render('Album', False, (255, 255, 255))
    currentSongArtist = appFont.render('Artist', False, (255, 255, 255))
    
    audio = None

    currentSongAlbumArt = None

    q = []

    def __init__(self):
        pygame.mixer.init()
        self.currentIndex = 0
        pygame.mixer.music.set_endevent(self.SONG_END)
        self.currentSongTitle = appFont.render('Title', False, (255, 255, 255))
        self.currentSongAlbum = appFont.render('Album', False, (255, 255, 255))
        self.currentSongArtist = appFont.render('Artist', False, (255, 255, 255))

    def getInfo(self):
        audio = MP3(self.q[self.currentIndex], ID3=ID3)
        # Find album artwork
        for tag in audio.tags.values():

            # APIC = Attached Picture
            if tag.FrameID == "APIC":

                imageData = tag.data

                # Convert bytes to image
                image = Image.open(io.BytesIO(imageData))

                # Resize image
                image = image.resize((100, 100))

                # Convert PIL image to pygame surface
                mode = image.mode
                size = image.size
                data = image.tobytes()

                self.currentSongAlbumArt = pygame.image.fromstring(data, size, mode)

                break
        title = audio.tags.get("TIT2")
        artist = audio.tags.get("TPE1")
        album = audio.tags.get("TALB")  

        self.currentSongTitle = appFont.render(
        str(title) if title else "Unknown Title",
        True,
        (255,255,255)
        )

        self.currentSongArtist = appFont.render(
            str(artist) if artist else "Unknown Artist",
            True,
            (255,255,255)
        )

        self.currentSongAlbum = appFont.render(
            str(album) if album else "Unknown Album",
            True,
            (255,255,255)
        )  

    def addSong(self, fileName):
        self.q.append("" + musicDirectory + fileName)


    def playCurrentSong(self):
        if not self.q:
            return
        self.getInfo()
        pygame.mixer.music.load(self.q[self.currentIndex])
        pygame.mixer.music.play()


    def playNext(self):
        self.getInfo()
        pygame.mixer.music.load(self.q[self.currentIndex])
        pygame.mixer.music.play()


    def update(self, event):
        if event.type == self.SONG_END:
            self.currentIndex += 1

            if self.currentIndex >= len(self.q):
                self.stop()
                return

            self.playNext()

    def setVolume(self, volume):
        pygame.mixer.music.set_volume(volume)


    def stop(self):
        pygame.mixer.music.stop()
        self.currentSongArtist = appFont.render('', False, (1,1,1))
        self.currentSongAlbum = appFont.render('', False, (1,1,1))
        self.currentSongTitle = appFont.render('', False, (1,1,1))
        self.currentSongAlbumArt = None


#funcs
def splashScreen():
    #screen.fill((0, 0, 0))  
    for alpha in range(0, 255, 5):
        splash.set_alpha(alpha)
        screen.blit(splash, (0, 0))
        pygame.display.flip()
        pygame.time.delay(100)








#startup
splashScreen()  

p = player()

p.addSong("biology.mp3")

p.addSong("cordate.mp3")

p.setVolume(.01)

p.playCurrentSong()


#this is the main software loop
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
        p.update(event)
      
    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")





    #audio player display logic
    if p.currentSongAlbumArt:
        screen.blit(p.currentSongAlbumArt, (50, 50))
    

    screen.blit(p.currentSongTitle, (200,50))
    screen.blit(p.currentSongAlbum, (200,100))
    screen.blit(p.currentSongArtist, (200,150))





    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(30)  # limits FPS to number

pygame.quit()