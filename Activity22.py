color = []
#I used colors instead of fruits
color =["Red", "Blue", " Green", "Yellow", "Violet", " Black"]
print(color)

#list_Functions
color.append("Magenta")
color.append("Maroon")
color.append("Grey")
color.append("White")
color.append("Orange")
print(color)
color.insert(5, "Navy Blue")
print(color)

color.pop()
color.pop(1)
color.pop(7)
print(color)
color.remove("Magenta")
print(color)


#List slicing
print(color[2])
print(color[-1])
print(color[4])


#using fruits

fruit_basket = [""] #empty list

fruit_basket = ["longgan","lipute","duhat","atis"]

#add
fruit_basket.append("banana")
fruit_basket.append("orang")
fruit_basket.append("grapes")
fruit_basket.append("mango")
fruit_basket.append("apple")

print(fruit_basket)


fruit_basket.insert(2,"pineapple")
fruit_basket.pop(2) #deletes pineapple
print(fruit_basket)

fruit_basket.remove('orang')
print(fruit_basket)

print(fruit_basket[2])
print(fruit_basket[0 : 4]) 
fruit_basket.insert(2,"pineapple")
