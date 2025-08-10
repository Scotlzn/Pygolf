import pygame, sys, json, time
from ball import Ball
from tile import Tile
from ui import UI
from button import Button

class Game:
	pygame.init()
	font = pygame.font.SysFont(None, 50)
	bfont = pygame.font.SysFont(None, 20)
	def __init__(self, display_surface):
		self.display_surface = display_surface
		self.upscale = 800/self.display_surface.get_width()
		self.screen_height = self.display_surface.get_height()
		self.screen_width = self.display_surface.get_width()

		self.level = 1
		self.gameEnded = False
		self.setup_game()

		self.quitButton = Button(240-37, 340, 75, 50, "Quit Game", self.bfont, (0,0,0), (255, 0, 0), (255,255,255))
  
	def render_background(self):
		colors = ['#32cd32', '#228b22']
		tileSize = 32
		for file in range(int(self.screen_height/tileSize)):
			for rank in range(int(self.screen_width/tileSize)):
				color = colors[0] if (file + rank) % 2 != 0 else colors[1]
				pygame.draw.rect(self.display_surface, color, (rank*tileSize, file*tileSize, tileSize, tileSize))

	def end_of_game(self):
		self.display_surface.fill('black')
		text = self.font.render('Thank You For Playing :)', 1, (255,255,255))
		self.display_surface.blit(text, (40, 200))
		mouseX, mouseY = pygame.mouse.get_pos()
		mouseX = int(mouseX / self.upscale)
		mouseY = int(mouseY / self.upscale)
		self.quitButton.changeColor((mouseX, mouseY))
		self.quitButton.update(self.display_surface)

	def setup_game(self):	
		self.tiles = self.create_tiles()
		self.ball = Ball(self.display_surface, (240, 432), self.tiles)
		self.ui = UI(self.display_surface, self, self.ball)		

	def restart_level(self):
		self.ball = Ball(self.display_surface, (240, 432), self.tiles)

	def load_json(self, level):
		d = json.load(open('levels/' + level + '.json'))
		return d			

	def create_tiles(self):
		out = []
		level = 'level' + str(self.level)
		data = self.load_json(level)
		length = len(data)
		for i, tile in enumerate(data):
			if i == length-1: # Hole
				out.append(Tile(self.display_surface, (tile[0][0], tile[0][1]), (tile[1][0], tile[1][1]), 0, 'hole'))
			else: # Tile
				out.append(Tile(self.display_surface, (tile[0][0], tile[0][1]), (tile[1][0], tile[1][1]), tile[2], tile[3]))

		return out

	def update_tiles(self):
		for tile in self.tiles:
			tile.update()

	def check_state(self):
		if self.ball.inHole == True:
			self.ball = 0
			self.level += 1
			if self.level > 5:
				self.gameEnded = True
			else:
				self.setup_game()
		elif not self.ball.alive:
			self.restart_level()

	def input(self):
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				sys.exit()
			if event.type == pygame.MOUSEBUTTONDOWN:
				if self.ball != 0:
					self.ball.mouse_click()
				else:
					mouseX, mouseY = pygame.mouse.get_pos()
					mouseX = int(mouseX / self.upscale)
					mouseY = int(mouseY / self.upscale)
					if self.quitButton.checkForInput((mouseX, mouseY)):
						pygame.quit()
						sys.exit()

	def update(self):
		self.render_background()
		self.update_tiles()
		self.input()
		if self.ball != 0:
			self.ball.update()
			self.check_state()
		self.ui.update()
		if self.gameEnded:
			self.end_of_game()