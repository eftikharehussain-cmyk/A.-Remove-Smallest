# A.-Remove-Smallest
t = int(input())
for _ in range(t):
	n = int(input())
	count = 0
	lst = list(map(int, input().split()))
	lst.sort()
	for i in range(n - 1):
		s = lst[i + 1] - lst[i] 
		if s > 1:
			count += 1
	if count >= 1:
		print("NO")
	else:
		print("YES")
