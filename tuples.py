def partition (num):
	return (num,None) if num % 2 == 0 else (None,num)


print(partition(36))

def partition_list (arr):
	res = []
	for num in arr:
		res.append(partition (num))
	return res
print(partition_list ([1,2,3,4,5,76,7,8]))
