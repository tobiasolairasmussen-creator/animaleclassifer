import pygame
from Button import Button
pygame.init()

screen = pygame.display.set_mode((600,400))
pygame.display.set_caption("main menu")

BG = pygame.image.load("IMG_0503.jpeg")
BG = pygame.transform.scale(BG, (600, 400))

def play():
  while True:
    
    play_mouse_pos = pygame.mouse.get_pos()
    screen.fill("black")
    play_text = get_font(45).render("this is the play screen", True, "white")
    play_rect = play_text.get_rect(center=(640, 260))
    screen.blit(play_text, play_rect)

    play_back = Button=(image is None, pos=(640, 460),
                          text_input="back", font=font.get_size(75), baseCol="white", hoverCol="green")
    

 
  


