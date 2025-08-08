import pygame
import random

# setting up some initial parameters
WIDTH, HEIGHT = 1600, 900
BLOCK_SIZE = 50

pygame.font.init()
score_font = pygame.font.SysFont("consolas", 20)  # or any other font you'd like
score = 0

# color definition
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# initialize pygame
pygame.init()

# setting up display
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)



# setting up clock
clock = pygame.time.Clock()

# snake and food initialization
snake_pos = [[WIDTH//2, HEIGHT//2]]
snake_speed = [0, BLOCK_SIZE]

teleport_walls = True  # set this to True to enable wall teleporting




image_start_score = 3

def update_image():
    global score
    global imp 
    global image_start_score
    image_names = ['1', '2', '3', '3-paint', '4', '5', '6', '7', '8', '9', '9-cake','10', '11', '12', '13', '14', '14-girl','15','16','17','18', 'crown']
   
    if score >= image_start_score:
        if score < image_start_score + len(image_names):
            # create a surface object, image is drawn on it.
            path = '/home/klinkby/Documents/privat/NiklasKonfirmation/pic/' + image_names[score-image_start_score] + '.jpg'
            image = pygame.image.load(path)
            scale = image.get_width()/ image.get_height()
            proper_scale = WIDTH /HEIGHT
            if scale  > proper_scale : # widths større end higth-> langt smalt pilled: 
                scale_width = WIDTH
                scale_hight = WIDTH / scale
            else: # hight større: højere end bredt. 
                scale_width = HEIGHT * scale
                scale_hight = HEIGHT
            imp = pygame.transform.scale(image, (scale_width, scale_hight))
        
 
        
    


def generate_food():
    while True:
        x = random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE ) * BLOCK_SIZE
        y = random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE ) * BLOCK_SIZE
        food_pos = [x, y]
        if food_pos not in snake_pos:
            return food_pos
        
food_pos = generate_food()

def draw_objects():
    global imp
    win.fill((0, 0, 0))
    if score >=image_start_score: 
        win.blit(imp, (WIDTH/2 - imp.get_width()/2, HEIGHT/2 - imp.get_height()/2))
    
    for pos in snake_pos:
        pygame.draw.rect(win, WHITE, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
    pygame.draw.rect(win, RED, pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE))
    # Render the score
    score_text = score_font.render(f"Score: {score}", True, WHITE)
    win.blit(score_text, (10, 10))  # draws the score on the top-left corner

def next_level():
    global food_pos, score
    food_pos = generate_food() # generate new food
    score += 1  # increment score when food is eaten
    update_image()

def set_level(level):
    global food_pos, score, image_start_score
    food_pos = generate_food() # generate new food
    score =  image_start_score + level   # increment score when food is eaten
    update_image()
    for i in range(level + image_start_score):
        new_head = [snake_pos[0][0] + snake_speed[0], snake_pos[0][1] + snake_speed[1]]
        snake_pos.insert(0, new_head)
        

def update_snake():
    global food_pos, score
    new_head = [snake_pos[0][0] + snake_speed[0], snake_pos[0][1] + snake_speed[1]]
    
    if teleport_walls:
        # if the new head position is outside of the screen, wrap it to the other side
        if new_head[0] >= WIDTH:
            new_head[0] = 0
        elif new_head[0] < 0:
            new_head[0] = WIDTH - BLOCK_SIZE
        if new_head[1] >= HEIGHT:
            new_head[1] = 0
        elif new_head[1] < 0:
            new_head[1] = HEIGHT - BLOCK_SIZE

    if new_head == food_pos:
        next_level()
    else:
        snake_pos.pop() # remove the last element from the snake
    
    snake_pos.insert(0, new_head) # add the new head to the snake


def game_over():
    # game over when snake hits the boundaries or runs into itself
    if teleport_walls:
        return snake_pos[0] in snake_pos[1:]
    else:
        return snake_pos[0] in snake_pos[1:] or \
            snake_pos[0][0] > WIDTH - BLOCK_SIZE or \
            snake_pos[0][0] < 0 or \
            snake_pos[0][1] > HEIGHT - BLOCK_SIZE or \
            snake_pos[0][1] < 0


def game_over_screen():
    global score
    win.fill((0, 0, 0))
    game_over_font = pygame.font.SysFont("consolas", 50)
    game_over_text = game_over_font.render(f"Game Over! Score: {score}", True, WHITE)
    win.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - game_over_text.get_height() // 2))
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    run()  # replay the game
                    return
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()  # quit the game
                    return



def start_screen():
    game_over_font = pygame.font.SysFont("consolas", 50)
    game_over_text = game_over_font.render(f"Nicklas' Konfirmation", True, WHITE)
    win.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - game_over_text.get_height() // 2))
    pygame.display.update()

    
    while True:
        for event in pygame.event.get():
           
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                   return
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()  # quit the game
                    return
    


def run():
    start_screen()
    global snake_speed, snake_pos, food_pos, score
    snake_pos = [[WIDTH//2, HEIGHT//2]]
    snake_speed = [BLOCK_SIZE, 0]
    food_pos = generate_food()
    score = 0
    running = True
    update_image()
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_1:
                    set_level(2)
                if event.key == pygame.K_2:
                    set_level(4)
                if event.key == pygame.K_3:
                    set_level(6)
                if event.key == pygame.K_4:
                    set_level(8)
                if event.key == pygame.K_5:
                    set_level(10)
                if event.key == pygame.K_6:
                    set_level(12)
                if event.key == pygame.K_7:
                    set_level(14)
                if event.key == pygame.K_8:
                    set_level(16)
                if event.key == pygame.K_9:
                    set_level(18)
                if event.key == pygame.K_w:
                    set_level(21)
            
            
            keys = pygame.key.get_pressed()
            for key in keys:
                if keys[pygame.K_UP]:
                    # when UP is pressed but the snake is moving down, ignore the input
                    if snake_speed[1] == BLOCK_SIZE:
                        continue
                    snake_speed = [0, -BLOCK_SIZE]
                if keys[pygame.K_DOWN]:
                    # when DOWN is pressed but the snake is moving up, ignore the input
                    if snake_speed[1] == -BLOCK_SIZE:
                        continue
                    snake_speed = [0, BLOCK_SIZE]
                if keys[pygame.K_LEFT]:
                    # when LEFT is pressed but the snake is moving right, ignore the input
                    if snake_speed[0] == BLOCK_SIZE:
                        continue
                    snake_speed = [-BLOCK_SIZE, 0]
                if keys[pygame.K_RIGHT]:
                    # when RIGHT is pressed but the snake is moving left, ignore the input
                    if snake_speed[0] == -BLOCK_SIZE:
                        continue
                    snake_speed = [BLOCK_SIZE, 0]
                if keys[pygame.K_ESCAPE]:
                    # when RIGHT is pressed but the snake is moving left, ignore the input
                    pygame.quit()
                    return
           
                    
                    
                            
        draw_objects()
        update_snake()
        if game_over():
            game_over_screen()
            break
        pygame.display.update()
        clock.tick(10)
    pygame.quit()


if __name__ == '__main__':
    run()