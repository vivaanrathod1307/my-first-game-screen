import pygame
pygame.init()
#Create game window 
screen=pygame.display.set_mode((500,500))
#Set caption
pygame.display.set_caption("My first game screen")
#Background color (Grey)
BG_COLOR = (58, 58, 58)

#Load Image
image = pygame.image.load("image.png")
image = pygame.transform.scale(image, (300, 300))

# Get image rect and center it
image_rect = image.get_rect(center=(500 // 2, 500 // 2))

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill(BG_COLOR)

    # Draw image at center
    screen.blit(image, image_rect)

    # Update display
    pygame.display.update()

pygame.quit()