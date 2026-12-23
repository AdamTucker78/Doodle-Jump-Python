import Globals
import pygame


class character():
  def __init__(self, image, x, y):
    self.image = image
    self.x = x
    self.y = y
    self.xvel = 0
    self.yvel = 0

  def update(self):
    self.x += self.xvel
    self.y += self.yvel
    self.yvel += Globals.GRAVITY
    if self.xvel > 0:
      self.image = pygame.transform.scale(pygame.image.load("Assets/Avatarright.png"), (50, 50))
    else:
      self.image = pygame.transform.scale(pygame.image.load("Assets/Avatarleft.png"), (50, 50))
  
  def collision(self):
    self.yvel += Globals.GRAVITY
    if self.y >= Globals.SCREEN_HEIGHT-50:
      self.yvel *= Globals.BOUNCE_COEFF
      self.y += self.yvel

  def draw(self):
    Globals.screen.blit(self.image, (self.x, self.y))

Globals.Avatar = character(pygame.transform.scale(pygame.image.load("Assets/Avatarright.png"), (50, 50)), Globals.SCREEN_WIDTH//2 - 25, Globals.SCREEN_HEIGHT//2)