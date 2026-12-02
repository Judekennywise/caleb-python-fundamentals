import random

#Lists
fruits = ["mango", "banana", "orange"]
scores = [70, 85, 90, 65]

pick_banana = fruits[1]

#print(pick_banana)
#print(len(fruits))
random_item = random.choice(fruits)
#print(random_item)

#useful list tools
# fruits.append("pineapple") # adds to the end of the list
# print(len(fruits)) # 4, the number of items
# print(fruits) 

# for fru in fruits:
#     print("I like " + fru)


scores = [70, 85, 90, 65, 50, 95]
pass_count = 0

for score in scores:
    if score >= 70:
        print(str(score) + " is a pass")
        pass_count = pass_count + 1
    else:
        print(str(score) + " is a fail")


print("Total passes: " + str(pass_count))
print("Out of: " + str(len(scores)) + " scores")