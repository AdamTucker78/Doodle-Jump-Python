import Globals
import pygame
import random

#Constants for platform generation determining how far apart platforms can be vertically
MIN_GAP = 40
MAX_GAP = 100

class Platform():
  def __init__(self, x, y):
    self.image = pygame.transform.scale(pygame.image.load("Assets/GreenPlatform.png"), (Globals.PLATFORM_WIDTH, Globals.PLATFORM_HEIGHT))
    self.x = x
    self.y = y

  def draw(self):
    Globals.screen.blit(self.image, (self.x, self.y))

  #move platforms down screen with game speed and reset them to the top of the screen when they go off the bottom
  def update(self):
    self.y += Globals.SPEED
    if self.y >= Globals.SCREEN_HEIGHT:
      self.y = -Globals.PLATFORM_HEIGHT
      self.x = random.randint(0, Globals.SCREEN_WIDTH - Globals.PLATFORM_WIDTH)

#list storing all platform objects, including the menu platform which is always present
Platforms = []
#menu platform is always present and is used for the main menu and starting platform
Menu_platform = Platform(Globals.SCREEN_WIDTH // 2 - Globals.PLATFORM_WIDTH // 2, Globals.SCREEN_HEIGHT*0.75)
Platforms.append(Menu_platform)

#empty the Platforms list and add the menu platform back in for when menu is called making only menu platform visible
def ClearPlatforms():
  Platforms.clear()
  Menu_platform.x = Globals.SCREEN_WIDTH // 2 - Globals.PLATFORM_WIDTH // 2
  Menu_platform.y = Globals.SCREEN_HEIGHT*0.75
  Platforms.append(Menu_platform)

#make the rest of the platofmrs when the game starts, random x and y position using a minimum and max distance from previous platform
def CreatePlatforms():
  ClearPlatforms()
  for PlatformIndex in range(Globals.NUM_PLATFORMS):
    if PlatformIndex == 0:
      continue
    #platforms can be at any vertical position
    x = random.randint(0, Globals.SCREEN_WIDTH - Globals.PLATFORM_WIDTH)
    #platforms must be at least MIN_GAP and at most MAX_GAP pixels above the previous platform
    y = Platforms[PlatformIndex-1].y - random.randint(MIN_GAP, MAX_GAP)
    Platforms.append(Platform(x, y))

def UpdatePlatforms():
  for Platform in Platforms:
    Platform.update()
    Platform.draw()