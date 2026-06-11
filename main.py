import sys

import pygame
from asteroidfield import AsteroidField
from asteroids import Asteroid
from circleshape import CircleShape
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS
from logger import log_event, log_state
from player import Player
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')

    updatable : pygame.sprite.Group[CircleShape] = pygame.sprite.Group()
    drawable : pygame.sprite.Group[CircleShape]= pygame.sprite.Group()
    asteroids : pygame.sprite.Group[Asteroid] = pygame.sprite.Group()
    shots : pygame.sprite.Group[CircleShape] = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable,drawable,asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable,shots)


    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2,PLAYER_RADIUS)
    asteroid_field = AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
        for d in drawable:
            d.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60)/1000
        


if __name__ == "__main__":
    main()
