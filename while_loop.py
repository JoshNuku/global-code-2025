for i in range(1,8):
	if i < 4 :
		print('*' * (i % 4))
	else :
		print('*' *( 4 - (i % 4))) 
