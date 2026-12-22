a = input()
print(a.replace("-","/"))




a = input()
up = False
lo = False
dec = False 
for c in a:
    if c.isupper():
        up = True
    if c.islower():
        lo = True
    if c.isdecimal():
        dec = True
        
if up and lo and dec:
    print("Valid Password")
    
else:
    print("Invalid Password")
