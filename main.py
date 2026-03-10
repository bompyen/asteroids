import pygame
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from logger import log_state
from player import Player



def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH} \nScreen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

    game_clock = pygame.time.Clock()
    dt = 0
    player = Player(x = SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    
    
    while True:
        log_state()

        screen.fill("black")

        player.draw(screen)
        player.update(dt)

        pygame.display.flip()



        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        dt_s = game_clock.tick(60)
        dt = dt_s/1000
        
        

    



if __name__ == "__main__":
    main()
