from enum import Enum
import pygame
import BackgroundControl
import Globals
import PlatformControl
import AvatarControl

#create screen, icon and caption for the game window
pygame.init()
Globals.screen = pygame.display.set_mode((Globals.SCREEN_WIDTH, Globals.SCREEN_HEIGHT))
pygame.display.set_caption("Doodle Jump")
pygame.display.set_icon(pygame.image.load("Assets/Avatarright.png"))

#created clock to control fps
Clock = pygame.time.Clock()

#enumaeration for statemachine controlling game phases
class GameStates(Enum):
  MAIN_MENU = 1
  PLAYING = 2
  GAME_OVER = 3

def mainloop():
  running = True
  game_state = GameStates.MAIN_MENU
  while running ==  True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False

    #game speed at zero making stationary game in menu stage
    if game_state == GameStates.MAIN_MENU:
      Globals.SPEED = 0
      #spacebar starts the game and creates the platforms for the game
      if pygame.key.get_pressed()[pygame.K_SPACE]:
        game_state = GameStates.PLAYING
        PlatformControl.CreatePlatforms()

    #game speed at 1 making the game move in the playing stage, escape key returns to menu and clears all platforms except the menu platform
    elif game_state == GameStates.PLAYING:
      Globals.SPEED = 1
      if pygame.key.get_pressed()[pygame.K_ESCAPE]:
        game_state = GameStates.MAIN_MENU
        PlatformControl.ClearPlatforms()

    BackgroundControl.update_background()
    PlatformControl.UpdatePlatforms()
    Globals.Avatar.update()
    Globals.Avatar.draw()
    Clock.tick(Globals.FPS)
    pygame.display.update()

mainloop()
