import pygame, math
from pygame import mixer

class Ball:
	pygame.mixer.init()
	sound_move = pygame.mixer.Sound('sounds/ball_hit.wav')
	def __init__(self, display_surface, pos, tiles):
		self.display_surface = display_surface
		self.upscale = 800/self.display_surface.get_width()
		self.screen_height = self.display_surface.get_height()
		self.screen_width = self.display_surface.get_width()

		self.image = pygame.image.load('assets/ball.png')
		self.image.set_colorkey((0,0,0))

		self.rect = self.image.get_rect()
		self.tiles = tiles

		self.x = pos[0]
		self.y = pos[1]
		self.velocityX = 0
		self.velocityY = 0

		self.friction = 0

		self.inHole = False
		self.alive = True

	def calculate_velocity(self):
		mouseX, mouseY = pygame.mouse.get_pos()
		mouseX /= self.upscale; mouseY /= self.upscale
		aLength = int(mouseX-self.x)
		bLength = int(mouseY-self.y)	
		return aLength, bLength

	def mouse_click(self):
		if self.velocityX == 0 and self.velocityY == 0:
			a, b = self.calculate_velocity()
			self.velocityX = -a/25
			self.velocityY = -b/25
			self.friction = 1
			self.sound_move.play()

	def input(self):
		if self.velocityX == 0 and self.velocityY == 0:
			mouseX, mouseY = pygame.mouse.get_pos()
			mouseX /= self.upscale; mouseY /= self.upscale
			aLength, bLength = self.calculate_velocity()
			cLength = int(abs(math.sqrt((aLength*aLength) + (bLength*bLength))))
			#pygame.draw.line(self.display_surface, (255,255,255), (mouseX, mouseY), (self.x, mouseY)) # a
			#pygame.draw.line(self.display_surface, (255,255,255), (self.x, mouseY), (self.x, self.y)) # b	
			pygame.draw.line(self.display_surface, (255,255,255), (mouseX, mouseY), (self.x, self.y)) # c
			
			# after ball
			#pygame.draw.line(self.display_surface, (255,255,255), (self.x, self.y-bLength), (self.x-aLength, self.y-bLength)) # a
			#pygame.draw.line(self.display_surface, (255,255,255), (self.x, self.y), (self.x, self.y-bLength)) # b
			#pygame.draw.line(self.display_surface, (255,255,255), (self.x-aLength, self.y-bLength), (self.x, self.y)) # c

			# Mid A
			#pygame.draw.line(self.display_surface, (255,255,255), (((self.x-aLength)+(self.x))/2, (self.y-bLength)), (((self.x-aLength)+(self.x))/2, ((self.y-bLength)+(self.y))/2))
			# Mid B
			#pygame.draw.line(self.display_surface, (255,255,255), (self.x, ((self.y-bLength)+(self.y))/2), (((self.x-aLength)+(self.x))/2, ((self.y-bLength)+(self.y))/2))
			endpoint = (((self.x-aLength)+(self.x))/2, ((self.y-bLength)+(self.y))/2)
			pygame.draw.line(self.display_surface, (255,255,255), (self.x, self.y), endpoint)	

	def tile_collisions(self):
		hitlist = []
		for tile in self.tiles:
			if self.rect.colliderect(tile.rect):
				if tile.type == 'hole':	
					self.inHole = True
				elif tile.type == 'hazard':
					self.alive = False
				else:
					hitlist.append(tile.rect)
		return hitlist

	def collision(self):
		# Correctly allign rect to topleft of sprite
		self.rect = pygame.Rect(self.x-8, self.y-8, 16, 16)
		#pygame.draw.rect(self.display_surface, (255,255,255), self.rect, 2)

		# collision with tiles
		hitlist = self.tile_collisions()
		if hitlist != []:
			collision_tolerance = 25
			for col in hitlist:
				if abs(col.top - self.rect.bottom) < collision_tolerance and self.friction > 0:
					self.velocityY *= -1
				if abs(col.bottom - self.rect.top) < collision_tolerance and self.friction > 0:
					self.velocityY *= -1
				if abs(col.right - self.rect.left) < collision_tolerance and self.friction > 0:
					self.velocityX *= -1
				if abs(col.left - self.rect.right) < collision_tolerance and self.friction > 0:
					self.velocityX *= -1

		# collision with edges
		if self.rect.right >= self.screen_width or self.rect.left <= 0:
			self.velocityX *= -1
		if self.rect.bottom >= self.screen_height or self.rect.top <= 0:
			self.velocityY *= -1	

	def move(self):
		self.x += self.velocityX * self.friction
		self.y += self.velocityY * self.friction

		if self.friction > 0:	
			self.friction -= 0.01
		else:
			self.friction = 0
		if abs(self.friction) < 0.05:
			self.velocityX = 0
			self.velocityY = 0

	def render(self):
		self.display_surface.blit(self.image, (self.x-8, self.y-8))

	def update(self):
		self.input()
		self.collision()
		self.move()
		self.render()