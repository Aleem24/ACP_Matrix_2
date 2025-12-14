x = [[1,2,3],
     [4,5,6],
     [7,8,9]]

answer = 0

# 12 15 18 = answer
for i in range(len(x)): #i = row and j = column
    for j in range(len(x[0])):
        answer = answer +  x[j][i]
    print(answer) 
    answer = 0