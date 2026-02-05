class Instagram:
    def __init__(self,title, description, creator_name, location):  
        self.title = title
        self.description = description
        self.creator_name = creator_name
        self.location = location
        self.likes = 0
        self.comments = []
    def display_title(self):
        print("The title of the reel is ",self.title)

    def display_description(self):
        print("The description of the reel is ",self.description)
   
    def display_likes(self):
        print("The likes of the reel is ",self.likes)

    def display_creator_name(self):
        print("The creator name is", self.creator)

    def display_location(self):
        print("The location is", self.location)

    def display_comment(self):
        if len(self.comments) == 0:
            print("No comments yet")
        else:
            print("The comments are")
            for comment in self.comments:
                print("-", comment)
    
    def add_comment(self,comment):
        self.comments.append(comment)
    
    def delete_last_comment(self):
        temp_comment = self.comments.pop() # it will return the deleting part and then delete
        print("The last comment is deleted", temp_comment)
    
    def liked(self):
        self.likes += 1
    def disliked(self):
        if self.likes > 0:
            self.likes-=1


reel1=Instagram("dancing","dancing with friends","John","New York")

reel1.add_comment("comment1")
reel1.display_comment()
reel1.delete_last_comment()
reel1.display_comment()




# reel2=Instagram("finance minister conference","finance minister conference with friends")
# reel1.liked() 
# reel2.liked() 
# reel1.disliked() 
# reel1.display_likes()
# reel2.display_likes()


# print(id(reel1))
# print(id(reel2))


