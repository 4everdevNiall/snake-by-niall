import pygame # allows modules to be used for games, such as graphics, sound, animation and k&m movements
import random # allows modules to be used to create random numbers and execute random operations

pygame.init() # this initiates and starts all the modules we will use
clock = pygame.time.Clock() # creates a stop watch for pygame modules to track time in a variable



screen = pygame.display.set_mode((600, 600)) # using the imported modules, it creates a window set by custom pixel sizes through screen variable
pygame.display.set_caption("Snake by Niall") # sets the name of the window
font = pygame.font.SysFont("Comic Sans", 24) # for styles within this font, apply them to whatever font is being called to


snake = [(100, 100)] # it holds values for its head and body segments, in a list as more positions will be appended
food = (random.randint(0, 29) * 20, random.randint(0,29) * 20) # creates a variable for food spawns in random, accessible areas that snap to the green box grid, and to spawn within game boundaries
dx = 20 # how much the green square moves horizontally each frame
dy = 0 # how much the green square moves vertically each frame
score = 0 # defines the starting score
game_over = False # the on and off switch the game stream
running = True # the on and off switch of the window


while running: # the loop to continously run the game, and to constantly refresh and wait for action  
    screen.fill((255, 255, 255)) # refreshes the screen to grey every frame for smooth graphics
    
    if not game_over: # if the game isnt over and continues run... 
        new_head = (snake[0][0] + dx, snake[0][1] + dy) # calculates where the head will be next frame . Takes the current head position and adds dx & dy, stores in it the new head
        snake.insert(0, new_head) # adds the new position to the front of the list, pushing the rest of the body back
    
        if new_head in snake [1:]: # if the new head of the increasing snake is colliding with the body, end the game
            game_over = True
        
        if snake[0] == food: # if the positions of the snake head match the position of food, increment user score by 1
            score += 1
            food = (random.randint(0, 29) * 20, random.randint(0,29) * 20) # if the positions match, food is called to respawn elsewhere using its stated values from earlier and 600 / 29 to fit the food in the grid
        else:
            snake.pop() # snake gets bigger as adding one to the list
    else:
        game_over_text = font.render("Game Over, R to restart, Q to quit", True, (20, 20, 20)) # if it is game over, use this variable and its styles to display on to the game box
        screen.blit(game_over_text, (100, 280))


    
    for segment in snake:
        pygame.draw.rect(screen, (100, 200, 100), (segment[0], segment[1], 20, 20)) # identifies which screen to display on, then mixes colors to create a green snake and draws a square for every frame and using spawns points
    pygame.draw.rect(screen, (100, 0, 0), (food[0], food[1], 20, 20)) # identifies which screen to display on, creates the food and its colour as well as its grid path and using spawns points
    
    user_score = font.render(f"Score: {score}", True, (20, 20, 20)) # creates a variable for the players score and calls font to add the style and to refernce the player score to display it
    screen.blit(user_score, (10,10)) # on the game box screen, stamps this variable and its contents and distance from edges
    
    pygame.display.flip() # brings the drawn content into the gameplay screen
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False # while this code runs, movements and strokes are collected for the code to decide what to do based on which input, this being pressing X to the close the window
        
        if event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_q: # if the key being pressed is q, quit the window
                    running = False
                if event.key == pygame.K_r: # if the key being pressed is r, reset the game to its original values to restart
                    snake = [(100, 100)]
                    score = 0
                    dx = 20
                    dy = 0
                    food = (random.randint(0, 29) * 20, random.randint(0, 29) * 20)
                    game_over = False
            else:
                if event.key == pygame.K_UP: # if it the up arrow is being pressed up, go up by these directions
                    dy = -20
                    dx = 0
                if event.key == pygame.K_DOWN: # if it the down arrow is being pressed up, go down by these directions
                    dy = 20
                    dx = 0
                if event.key == pygame.K_LEFT: # if it the left arrow is being pressed up, go left by these directions
                    dy = 0
                    dx = -20
                if event.key == pygame.K_RIGHT: # if it the right arrow is being pressed up, go right by these directions
                    dy = 0
                    dx = 20


        
    if snake[0][0] >= 600 or snake[0][1] >= 600 or snake[0][0] < 0 or snake[0][1] < 0: # if the positions of any of the green box positions leave the size of the game box, end the loop
        game_over = True
    
    
    
    
    
    
    
    clock.tick(10) # limits the loop going no faster than 10 frames per second
pygame.quit()
