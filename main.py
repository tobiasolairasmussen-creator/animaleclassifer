import pygame
from Button import Button
pygame.init()

screen = pygame.display.set_mode((600,400))
pygame.display.set_caption("main menu")

BG = pygame.image.load("IMG_0503.jpeg")
BG = pygame.transform.scale(BG, (600, 400))

def get_font(size):
    return pygame.font.Font(None, size)

def play():
    while True:
        play_mouse_pos = pygame.mouse.get_pos()
        screen.fill("black")
        play_text = get_font(45).render("this is the play screen", True, "white")
        play_rect = play_text.get_rect(center=(300, 200))
        screen.blit(play_text, play_rect)

        play_back = Button(image=None, pos=(300, 300),
                          text_input="BACK", font=get_font(75), baseCol="white", hoverCol="green")
        
        play_back.change_for_input(play_mouse_pos)
        play_back.update(screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_back.check_for_input(play_mouse_pos):
                    main_menu()
        
        pygame.display.update()

def main_menu():
    while True:
        screen.blit(BG, (0, 0))
        
        menu_mouse_pos = pygame.mouse.get_pos()
        
        menu_text = get_font(100).render("MAIN MENU", True, "#b68f40")
        menu_rect = menu_text.get_rect(center=(300, 100))
        
        play_button = Button(image=None, pos=(300, 250), 
                            text_input="PLAY", font=get_font(75), baseCol="#d7fcd4", hoverCol="White")
        quit_button = Button(image=None, pos=(300, 350), 
                            text_input="QUIT", font=get_font(75), baseCol="#d7fcd4", hoverCol="White")
        
        screen.blit(menu_text, menu_rect)
        
        for button in [play_button, quit_button]:
            button.change_for_input(menu_mouse_pos)
            button.update(screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.check_for_input(menu_mouse_pos):
                    play()
                if quit_button.check_for_input(menu_mouse_pos):
                    pygame.quit()
                    exit()
        
        pygame.display.update()

if __name__ == "__main__":
    main_menu()
    

 
  


