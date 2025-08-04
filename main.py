import pygame
import sys
from constants import *
from player import *
from asteroid import Asteroid
from asteroidfield import *
from circleshape import *
from shot import *

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)

    Player.containers = (updatable, drawable)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    field = AsteroidField()
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")

        # Update all objects in the updatable group
        updatable.update(dt)

        for asteroid in asteroids:
            if player.collides(asteroid):
                sys.exit("Game over!")
            
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides(asteroid):
                    shot.kill()
                    asteroid.split()


        # Draw all objects in the drawable group
        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()

        #limits display to 60 fps
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
