import pygame, sys
import asyncio
from game import Game
from button import Button

pygame.init()
WINDOW_SIZE = (800, 800)
screen = pygame.display.set_mode(WINDOW_SIZE)
display = pygame.surface.Surface((480, 480))
clock = pygame.time.Clock()

upscale = 800/display.get_width()

TITLE = "Pygolf "
icon = pygame.image.load('assets/ball.png')
icon.set_colorkey((0,0,0))
pygame.display.set_icon(icon)

async def menu():
	font = pygame.font.SysFont(None, 90)
	bfont = pygame.font.SysFont(None, 40)
	startButton = Button(160, 170, 150, 100, "Start Game", bfont, (0,0,0), (255, 0, 0), (255,255,255))
	running = True
	while running:
		display.fill('black')

		mouseX, mouseY = pygame.mouse.get_pos()
		mouseX = int(mouseX / upscale)
		mouseY = int(mouseY / upscale)
		startButton.changeColor((mouseX, mouseY))
		startButton.update(display)	

		text = font.render('Pygolf', 1, (255,255,255))
		display.blit(text, (135, 10))

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				sys.exit()
			if event.type == pygame.MOUSEBUTTONDOWN:
				if startButton.checkForInput((mouseX, mouseY)):
					running = False

		pygame.display.set_caption(TITLE + str(clock.get_fps()))
		surf = pygame.transform.scale(display, WINDOW_SIZE)
		screen.blit(surf, (0, 0))
		pygame.display.update()
		await asyncio.sleep(0)
		clock.tick(60)

async def game():
	game = Game(display)
	while True:
		display.fill('black')
		game.update()
		pygame.display.set_caption(TITLE + str(clock.get_fps()))
		surf = pygame.transform.scale(display, WINDOW_SIZE)
		screen.blit(surf, (0, 0))
		pygame.display.update()
		await asyncio.sleep(0)
		clock.tick(60)

asyncio.run(menu())
asyncio.run(game())