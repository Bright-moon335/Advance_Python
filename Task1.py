class Instagram:
    def __init__(self,title, description, Creator_name, location): 
        self.title = title
        self.description = description
        self.Creator_name = Creator_name
        self.location = location
        self.likes = 0
        self.comments = []
        # self.comments = ""

    def display_title(self):
        print("The title of the reel is ",self.title)

    def display_description(self):
        print("The description of the reel is ",self.description)

    def display_likes(self):
        print("The likes of the reel is ",self.likes)

    def display_Creator_name(self):
        print("The creator name is", self.Creator_name)

    def display_location(self):
        print("The location of the reel is", self.location)

    def display_comments(self):
        print('The comments on the reel is')
        for comment in self.comments:
            print(comment)

    def liked(self):
        self.likes += 1

    def disliked(self):
        if self.likes > 0:
            self.likes-=1

    def add_comment(self, comment):
        self.comments.append(comment)

    # def delete_comment(self, comment):
    #     comment.delete()

    def delete_comment(self, comment):
        if self.comments:
            self.comments.pop()

    
reel1=Instagram("dancing","dancing with friends",'Aliya','Mandya')
reel2=Instagram("finance minister conference","finance minister conference with friends", 'Rasheed','Noida')
reel1.disliked() 
reel1.liked() 
reel1.liked()
reel2.liked() 
reel1.disliked() 
reel1.display_likes()
reel2.display_likes()
reel1.display_Creator_name()
reel2.display_location()
reel1.add_comment('🤣🤣🤣🤣🤣')
reel1.add_comment('Nice Dance!')
reel1.add_comment('🔥')
reel1.display_comments()
reel1.delete_comment()
reel1.display_comments()