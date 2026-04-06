import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)

	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			angle = random.uniform(20, 50)
			vector_one = self.velocity.rotate(angle)
			vector_two = self.velocity.rotate(angle - angle * 2)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			split_one = Asteroid(self.position.x, self.position.y, new_radius)
			split_two = Asteroid(self.position.x, self.position.y, new_radius)
			split_one.velocity = vector_one * 1.20
			split_two.velocity = vector_two * 1.20

			