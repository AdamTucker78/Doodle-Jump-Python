import pygame
import Globals

class BackgroundImage():
  def __init__(self, x, y):
    self.image = pygame.transform.scale(pygame.image.load("Assets/Background.png"), (Globals.SCREEN_WIDTH, Globals.SCREEN_HEIGHT))
    self.x = x
    self.y = y

  def draw(self):
    Globals.screen.blit(self.image, (self.x, self.y))

  def update(self):
    self.y += Globals.SPEED
    #move the background image back to the top of the screen when it goes off the bottom
    if self.y >= Globals.SCREEN_HEIGHT:
      self.y = -Globals.SCREEN_HEIGHT

#three background images used to make the constant scrolling backdrop
BgImg1 = BackgroundImage(0, 0)
BgImg2 = BackgroundImage(0, -Globals.SCREEN_HEIGHT)
BgImg3 = BackgroundImage(0, -Globals.SCREEN_HEIGHT*2)
BackgroundImages = [BgImg1, BgImg2, BgImg3]

def update_background():
  for Image in BackgroundImages:
    Image.update()
    Image.draw()