import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED,PLAYER_TURN_SPEED, PLAYER_SPEED, SHOT_RADIUS
from shot import Shot

class Player(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.rotation = 0
        self.shoot_cooldown = 0

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen,"white",self.triangle(),LINE_WIDTH)

    def rotate(self,dt : float) -> None:
        self.rotation = (self.rotation + PLAYER_TURN_SPEED * dt)%360
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
    def move(self,dt):
        ve = pygame.math.Vector2(0,1)
        ve = ve.rotate(self.rotation)
        ve *= PLAYER_SPEED*dt
        self.position += ve
    def shoot(self):
        if self.shoot_cooldown > 0:
            return
        else:
            self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        s = Shot(self.position[0],self.position[1],SHOT_RADIUS)
        v2 = pygame.math.Vector2(0,1)
        v2 = v2.rotate(self.rotation)
        s.velocity = v2*PLAYER_SHOOT_SPEED
