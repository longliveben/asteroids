import pygame

from constants import *
from logger import log_state

def main():
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	# Game loop
	running = True
	while running:
		# Log current state (as required)
		log_state()
		# Queue loop
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		# Fill the screen with black
		screen.fill("black")
		# Update the display
		pygame.display.flip()
	# Constants (can adjust later)
	print("Starting Asteroids with pygame version: 2.6.1")
	print("Screen width: 1280")
	print("Screen height: 720")
	# Clean up pygame when exiting
	pygame.quit()

if __name__ == "__main__":
	main()
