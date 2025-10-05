# Create a tuple named weather with these elements - (1, 0, 0, 0, 1, 1, 0). 
# If the element is 1 then the value of rainy increases by 1 otherwise the value of sunny increases by 1.
# On the basis of the value of rainy and sunny, predict the weather.


weather = (1,0,0,0,1,1,0)

count1 = 0
count2 = 0

for i in weather:
    if i == 1:
        count1 += 1
    else:
        count2 += 1

if count1 > count2:
    print("It will be rainy")
else:
    print("It will be sunny.")
