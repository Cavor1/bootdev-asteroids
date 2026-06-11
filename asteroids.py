import random

from pygame import Surface
import pygame
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

from circleshape import CircleShape
from logger import log_event 
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        asteroid1_v = self.velocity.rotate(angle)
        asteroid2_v = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position[0],self.position[1],new_radius)
        asteroid2 = Asteroid(self.position[0],self.position[1],new_radius)
        asteroid1.velocity = 1.2*asteroid1_v
        asteroid2.velocity = 1.2*asteroid2_v
