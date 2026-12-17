import pygame

line_Thickness = 10
pygame.init()
screen = pygame.display.set_mode((1000, 600))
clock = pygame.time.Clock()
running = True

#Paddle Left Vectors
player_posOne = pygame.Vector2(30, 145)
player_LengthOne = player_posOne + pygame.Vector2(0, 100)

#Player Right Vectors
player_posTwo =  pygame.Vector2(970, 145)
player_LengthTwo = player_posTwo + pygame.Vector2(0, 100)

#Pongball Atr
PongballCoordinates = pygame.Vector2(500, 300)
BallThickness = 10
BallRadius = 10

pongVelocity = pygame.Vector2(5, 2)


while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
			
	screen.fill("Black")
	
	#player Left Paddle Drawn
	LeftPaddleLine = pygame.draw.line(screen, "White", player_posOne, player_LengthOne, line_Thickness)
	
	#player Right Paddle Drawn
	RightPaddleLine = pygame.draw.line(screen, "White", player_posTwo, player_LengthTwo, line_Thickness)
	
	
	
	
	
	keys = pygame.key.get_pressed()
	#Player one Movement.
	if keys[pygame.K_w] and player_posOne.y > 0:
		player_posOne.y -= 5
		player_LengthOne.y  -= 5
		
	if keys[pygame.K_s] and player_LengthOne.y < 600:
		player_posOne.y += 5
		player_LengthOne.y  += 5
		
	#Player Two Movement.
	if keys [pygame.K_UP] and player_posTwo.y > 0:
		player_posTwo.y -= 5
		player_LengthTwo.y -= 5
	
	if keys [pygame.K_DOWN] and player_LengthTwo.y < 600:
		player_posTwo.y += 5
		player_LengthTwo.y += 5
		
	
	
	#Ball hitting Boundaries	
	PongballCoordinates.x += pongVelocity.x
	PongballCoordinates.y += pongVelocity.y
	
	if PongballCoordinates.y > 600 - BallRadius:
		pongVelocity.y *= -1
		
	if PongballCoordinates.y <= BallRadius:
		pongVelocity.y *= -1
	
	if PongballCoordinates.x >= 1000 - BallRadius:
		pongVelocity.x *= -1
	
		
	if PongballCoordinates.x <= BallRadius:
		pongVelocity.x *= -1
	
	#PongBall	
	PongBall = pygame.draw.circle(screen, "White", PongballCoordinates, BallRadius, BallThickness)
		
	#Seeing if Ball Hits paddles
	
	if PongBall.colliderect(LeftPaddleLine):
		pongVelocity.x *= -1
		PongballCoordinates.x = 45
		
		
	if PongBall.colliderect(RightPaddleLine):
	   pongVelocity.x *= -1
	   PongballCoordinates.x = 955

	
		
    
	
	
		
	
		
	pygame.display.flip()
	
	clock.tick(60)
	
pygame.quit()
