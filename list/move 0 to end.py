a=[0,1,0,3,12]
result=[]
for num in a: 
     if num != 0:
        result.append(num)
zero_count= a.count(0)
result +=[0]* zero_count
print(result) 