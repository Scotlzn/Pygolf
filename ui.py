import pygame

class UI:

	pygame.init()
	font = pygame.font.SysFont(None, 25)	

	def __init__(self, display_surface, game, ball):
		self.display_surface = display_surface
		self.game = game
		self.ball = ball

	def render(self):
		levelValue = 'Level: ' + str(self.game.level)
		text = self.font.render(levelValue, 1, (255,255,255))
		self.display_surface.blit(text, (0,0))

	def update(self):
		self.render()