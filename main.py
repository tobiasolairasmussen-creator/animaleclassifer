import pygame
from Button import Button
import sys
import json



from sklearn.tree import DecisionTreeClassifier



pygame.init()



screen = pygame.display.set_mode((800,600))


BG = pygame.image.load("IMG_0503.jpeg")
BG = pygame.transform.scale(BG, (800, 600))

button_BG = pygame.image.load("Jungle_button.png")

def get_font(size):
    return pygame.font.Font(None, size)
    

x_train = [
    [27000],   
    [4000],    
    [40000],     
]
y_train = ["lion", "bird", "elephant"]

model = DecisionTreeClassifier()
model.fit(x_train, y_train)
    

def play():
    pygame.display.set_caption("play")
    
    
    
    play_BG = pygame.image.load("8451326.jpg")
    play_BG = pygame.transform.scale(play_BG, (800, 600))

    
    

    
    drawing = False
    rect = None
    start_pos = None

    marked_animals = []

    back_button = Button(
        pos=(100, 50),             
        text_input="back",         
        image=button_BG,                
        baseCol="White",           
        hoverCol="Green",           
        font=get_font(50)
    )

    try:
        with open("animal_coords.json") as f:
            marked_animals = json.load(f)
    except FileNotFoundError:
        marked_animals = []




    while True:


        
        play_mouse_pos = pygame.mouse.get_pos()
        screen.fill("black")
        screen.blit(play_BG, (0, 0))
        back_button.update(screen)
        back_button.change_colour(play_mouse_pos)



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_button.check_for_input(play_mouse_pos):
                    main_menu()
                else:
                    drawing = True
                    start_pos = event.pos

            elif event.type == pygame.MOUSEMOTION and drawing:
                x, y = start_pos
                width = event.pos[0] - x
                height = event.pos[1] - y
                rect = pygame.Rect(x, y, width, height)

            elif event.type == pygame.MOUSEBUTTONUP:
                drawing = False
                if rect:
                    marked_animals.append((rect.x, rect.y, rect.width, rect.height, rect.height * rect.width ))
                    with open("animal_coords.json", "w") as f:
                        json.dump(marked_animals, f)
                    prediction = model.predict([[rect.width * rect.height]])[0]
                    print("Animal marked:", (rect.y, rect.width, rect.height, rect.height * rect.width, int(rect.width / rect.height) ))
                    print(" ai think it is a:", prediction)

                    
                
                    rect = None


        if rect:
            pygame.draw.rect(screen, (57, 255, 20), rect, 5)
        pygame.display.update()


def main_menu():
    pygame.display.set_caption("main menu")
    
    title_text = get_font(80).render("THE JUNGLE", True, "white")
    text_width, text_height = title_text.get_size()
    title_BG = pygame.transform.scale(button_BG, (text_width + 260, text_height + 60))
    title_rect=title_BG.get_rect(center=(400, 200))
    screen.blit(title_BG, title_rect)
    title_text_rect = title_text.get_rect(center=(title_rect.center))
    screen.blit(title_text, title_text_rect)

    play_button = Button(
        pos=(400, 330),             
        text_input="PLAY",         
        image=button_BG,                
        baseCol="White",           
        hoverCol="Green",           
        font=get_font(50)
    )
    
    while True:
        screen.blit(BG, (0, 0))
        
        menu_mouse_pos = pygame.mouse.get_pos()


        screen.blit(title_BG, title_rect)
        screen.blit(title_text, title_text_rect)

        
        

        for button in [play_button]:
            button.change_colour(menu_mouse_pos)
            button.update(screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.check_for_input(menu_mouse_pos):
                    play()
        pygame.display.update()

main_menu()
                
                
        


