a = int(input())
c = 0
for i in range(1,a+1):
    for j in range(i+1,a+1):
        for k in range(j+1,a+1):
            if i+j+k == a:
                c += 1
print(c)




a = int(input())
b = int(input())
s = 0
if a<b:
    s = a
else:
    s = b
gcd = 1
for i in range(2,s+1):
    if a%i == 0 and b%i == 0:
       gcd = i
       continue   
print(gcd)
