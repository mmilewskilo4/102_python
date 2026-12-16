# Tablice
temp = [12, 15, 9, 21, 18, 7, 24]

avg=0
for i in temp:
    avg+=i
avg/=len(temp)
print(avg)

print('\n')
############################################################

maxi=0


############################################################

for dzien, t in enumerate(temp, start=1):
    if t > avg:
        print(f"Dzień {dzien}: {t} stopni")

############################################################