# #1-misol:oson varianti
ruyhat=[1,2,3,1,4,5,6,5]
print(ruyhat)
ruyhat.sort()
son=int(input("son="))
a = ruyhat.count(son)
n = ruyhat.index(son)
if a >= 2:
   ruyhat.pop(n)
print(ruyhat)


#universal holat

ruyhat = [1,3,2,5,4,5,1,4,2]
print(ruyhat)
x = 0
while x < len(ruyhat):
    if ruyhat.count(ruyhat[x] ) > 1 :
        ruyhat.pop(x)
    else :
        x = x + 1
print(ruyhat) 


