from circleshape import CircleShape
from constants import ASTEROID_KINDS, ASTEROID_MAX_RADIUS,ASTEROID_MIN_RADIUS,ASTEROID_SPAWN_RATE_SECONDS,LINE_WIDTH
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        rnd_angle = random.uniform(20,50)

        pos_vector = self.velocity.rotate(rnd_angle)
        neg_vector = self.velocity.rotate(-rnd_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        pos_asteroid = Asteroid(self.position.x,self.position.y, new_radius)
        neg_asteroid = Asteroid(self.position.x,self.position.y, new_radius)

        pos_asteroid.velocity = pos_vector * 1.2
        neg_asteroid.velocity = neg_vector * 1.2

