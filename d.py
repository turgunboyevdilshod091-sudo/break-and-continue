sonlar=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
for son in sonlar :
    if son==15 :
        break
    else:
        print(son, end="  ")
print()

for h in range(1,6) :
    son1=int(input("Son kiriting: "))
    if h>0 :
        print(son1)
    elif h<0 :
        continue

matn=input("Matn kiriting: ")
unlilar = "aeiou"

for harf in matn.lower():
    if harf in unlilar:
        continue   
    print(harf, end="")


for s in range(1,10) :
    son2=int(input("Son kiriting:"))
    if son2%7==0 :
        break
    else:
        print(son2)

royxat2=[1,2,5,8,-6,4,-45]
for d in royxat2 :
    if d<=0 :
        break
    else:
        print(d, end=" ")