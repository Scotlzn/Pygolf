import pygame, math

class Tile:
	def __init__(self, display_surface, pos, size, step, type):
		self.display_surface = display_surface

		self.size = size
		self.x = pos[0]
		self.y = pos[1]
		self.width = size[0]
		self.height = size[1]
		self.step = step
		self.type = type

		if self.type == 'hole': # Hole
			path = f'assets/hole.png'
			self.image = pygame.image.load(path)
			self.image.set_colorkey((255,255,255))
			self.rect = pygame.Rect(self.x, self.y, 32, 32)
		else: # Tile
			self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

	def render(self):
		if self.type == 'hole':
			self.display_surface.blit(self.image, (self.x, self.y))
		else:
			color = '#013220'
			if self.type == 'hazard':
				color = '#ff0000'
			pygame.draw.rect(self.display_surface, color, self.rect)
			if self.step == 0:
				pygame.draw.rect(self.display_surface, (0,0,0), self.rect, 4)
			else:
				for file in range(math.ceil(self.width/self.step)):
					for rank in range(math.ceil(self.height/self.step)):
						pygame.draw.rect(self.display_surface, (0,0,0), (self.x+self.step*file, self.y+self.step*rank, self.step, self.step), 4)
		#pygame.draw.rect(self.display_surface, (255,255,255), self.rect, 2)

	def update(self):
		self.render()