import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20,50)
        new_vel_1 = self.velocity.rotate(new_angle)
        new_vel_2 = self.velocity.rotate(-new_angle)
        new_size = self.radius - ASTEROID_MIN_RADIUS
        child_aster_1 = Asteroid(self.position.x,self.position.y, new_size)
        child_aster_2 = Asteroid(self.position.x, self.position.y, new_size)

        child_aster_1.velocity = new_vel_1 * 1.2
        child_aster_2.velocity = new_vel_2 * 1.2

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt