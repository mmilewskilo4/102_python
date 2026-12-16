# Pętle
######################
#while True:
#    print("XD")

######################

i=0

while i<10:
    print(i, end=" ")
    i+=1

print("\n")
###########################

i=0
while i<10:
    print(i, end=" ")
    i+=2
print("\n")
###########################

a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
while a!=b:
    if a>b: a-=b
    else: b-=a
print(a)