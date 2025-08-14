import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    Shot.containers = (updateable, drawable)
    Player.containers = (updateable, drawable)
    Asteroid.containers = (asteroids, updateable, drawable)
    AsteroidField.containers = (updateable,)

    shots = []

    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    asteroidfield = AsteroidField()
    while True: # running loop
        dt = clock.tick(60) / 1000   # frame rate
        for event in pygame.event.get():
            if event.type == pygame.QUIT:   # exit handling
                return
        screen.fill("black")   # display setup
        updateable.update(dt)
        for asteroid in asteroids: #collision handleing
            if asteroid.collision(player):
                print("Game Over!")
                sys.exit()
            for bullet in shots:    
                if asteroid.collision(bullet): #handles projectile colision and removes coliding bullet and asteroid
                    bullet.kill()
                    split_asteroids = asteroid.split()
                    if split_asteroids:
                        for a in split_asteroids:
                            asteroids.add(a)
        shots = [shot for shot in shots if shot.alive()]
        keys = pygame.key.get_pressed() # shoots gun from player location and direction
        if keys[pygame.K_SPACE]:
            shot = player.shoot()
            if shot is not None:
                shots.append(shot)
        for shot in shots:
            shot.update(dt)
            shot.draw(screen)
        for drawn in drawable:
            drawn.draw(screen)
        pygame.display.flip()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
if __name__ == "__main__":
    main()
