import pgzrun
import random

WIDTH=800
HEIGHT=600
TITLE= 

ITEMS=[]
CENTRE_X = WIDTH/2
CENTRE_Y = HEIGHT/2
FINAL_LEVEL = 6
START_SPEED = 10
CENTRE = (CENTRE_X,CENTRE_Y)
GAME_OVER = False
GAME_COLMPLETE = False
CURRENT_LEVEL = 1
items=[]
FONT_option = (255,255,255)

def draw():
    global GAME_OVER,GAME_COLMPLETE,items
    screen.clear()
    screen.blit("",(0,0))

    if GAME_OVER:
        display_message("GAME OVER","Try again.")
    elif GAME_COLMPLETE:
        display_message("YOU WON!","Well done")
    else:
        for item in items:
            item.draw()  
              
#def make_items(number_of_extra_items):

def get_option_to_create(number_of_extra_items):
    items_to_create = [""]

    for i in range(0, number_of_extra_items):
        random_option = random.choice(ITEMS)
        items_to_create.append (random_option)
    return items_to_create    



#def create_items(items_to_create):

#def layout_items(items_to_layout):

#def animate_items(items_to_animate):

#def handle_game_over():

#def handle_game_complete():

#def stop_animations(animations_to_stop):

def update():
    .y += 2

def display_message(head_text, sub_heading_text):
    screen.draw.text(head_text, fontsize= 60, center=CENTRE, color = "white")
    screen.draw.text(sub_heading_text, fontsize = 30, center = (CENTRE_X, CENTRE_Y + 30), color= "white")
    
def on_mouse_down(pos):
    if .collidepoint(pos):
        print("You clicked ")


        
pgzrun.go()