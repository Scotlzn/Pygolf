import pygame

class Button():
	def __init__(self, x, y, width, height, text_input, font, base_color, text_color, hovering_color):
		self.x = x
		self.y = y
		self.width = width 
		self.height = height
		self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
		self.font = font
		self.base_color, self.text_color, self.hovering_color = base_color, text_color, hovering_color
		self.text_input = text_input
		self.text = self.font.render(self.text_input, True, self.text_color)
		self.text_rect = self.text.get_rect(center=(self.rect.centerx, self.rect.centery))

	def update(self, screen):
		pygame.draw.rect(screen, self.base_color, self.rect)
		screen.blit(self.text, self.text_rect)

	def checkForInput(self, position):
		if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
			return True
		return False

	def changeColor(self, position):
		if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
			self.text = self.font.render(self.text_input, True, self.hovering_color)
		else:
			self.text = self.font.render(self.text_input, True, self.text_color)