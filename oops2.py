class Instagram:
    def __init__(self, title, description, creator_name, location):
        self.title=title
        self.description=description
        self.creator_name=creator_name
        self.location=location
        self.likes=0
        self.comments=[]

    def display_title(self):
        print("The title of the reel is", self.title)

    def display_description(self):
        print("The description of the reel is", self.description)

    def display_creator(self):
        print("The creator name is", self.creator_name)

    def display_location(self):
        print("The location of the reel is", self.location)

    def display_likes(self):
        print("The likes of the reel is", self.likes)

    def display_comments(self):
        if len(self.comments)==0:
            print("there are no comments yet")
        else:    
            print("Comments on the reel are:", self.comments)

    def liked(self):
        self.likes+=1

    def disliked(self):
        if self.likes > 0:
            self.likes -= 1

    def add_comment(self, comment):
        self.comments.append(comment)

    def remove_comment(self,comment):
        self.comments.remove(comment) 

    def delete_last_comment(self):
        self.comments.pop() 
        print("after deleting the last comment the comments are:",self.comments)   

reel1 = Instagram(
    "dancing",
    "dancing with friends",
    "Moulya",
    "Bangalore"
)

reel1.liked()
reel1.liked()

reel1.add_comment("Nice reel")
reel1.display_comments()
'''
reel1.add_comment("Amazing dance")
reel1.add_comment("you are a good dancer")'''
reel1.delete_last_comment()

reel1.display_comments()


reel2 = Instagram(
    "finance minister conference",
    "finance minister conference with friends",
    "modi",
    "Delhi"
)

reel2.add_comment("Very informative")
reel2.display_comments()

print(id(reel1))
print(id(reel2))
