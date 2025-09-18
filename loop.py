def fn (word, letter):
	for i in word:
		return i == letter
		
def sm (word):
	return fn(word,'s') and fn(word,'m')


print(sm('josh'))
