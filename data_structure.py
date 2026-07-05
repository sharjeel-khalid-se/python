# List
# Dictionary
# Tuple
# Set

#List
scores = [23 ,54 ,64, 45, 34, 54]
scores.append(64)
scores.pop()
scores.insert(2 , 43)
scores.sort()
sorted(scores)
scores[1:3]
scores[:-3]
len(scores)
sum(scores)
max(scores) , min(scores)

# Dictionary
user = {
    "name" : "sharjee",
    "age" : 20,
    "score" : 4.2
}

user["email"] = "sharjeelac@gmail.com"
user.get("phone" , "N/A")
user.keys()
user.values()
user.items()

# API Response Come as a Dict 
response = {
    "model" : "gpt-4",
    "choices" : [
        {
            "message" : {
                "content" : "Hello"
            }
        }
    ]
}

text = response["choices"][0]["message"]["content"]

# TUPLE
#unmutable can't change
points = (10.5, 11.5)  #coordinates, RGB , Fixed Data
x, y = points #unpack

#set  - unique values only
tags = {"python", "ai", "python"}
print(tags) # {'python', 'ai'} -- Duplicate Removed

# Set Operations -- Powerfull for Data Cleaning
a = {1,2,3}
b = {2,3,4}
a & b # {2, 3} Intersection
a | b # {1,2,3,4} Union
a - b # {1} Difference