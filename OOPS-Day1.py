# class and Object
# syntax
# class class_name:
#     def __init__(self,name,age):

# class reel_1:
#     def __init__(self,title,desc,likes): # constructor method
#         self.title = title
#         self.desc = desc
#         self.likes = likes

#     def method_name(self):
#         # implementation of the method

# object_name = class_name(title,desc)
# object_name.method_name(self)

# instagram reel creation

class Instagram:
    def __init__(self, title, description, likes=0):
        self.title = title
        self.description = description
        self.likes = likes

    def display_title(self):
        print("The title of the reel is ", self.title)
    def display_description(self):
        print("The description of the reel is ", self.description)
    def display_likes(self):
        print("The likes of the reel is ", self.likes)
    def liked(self):
        self.likes+=1
    def disliked(self):
        if self.likes > 0:
            self.likes-=1

reel1= Instagram('Dancing','Dancing with friends')
reel1.liked()
reel1.display_likes()
reel1.disliked()
reel1.display_likes()
reel1.display_title()