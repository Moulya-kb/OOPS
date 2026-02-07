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

    def display_likes(self):
        print("The likes of the reel is", self.likes)

    def liked(self):
        self.likes+=1

    def disliked(self):
        if self.likes > 0:
            self.likes -= 1 

reel1 = Instagram(
    "dancing",
    "dancing with friends",
    "Moulya",
    "Bangalore"
)

reel1.liked()
reel1.liked()


reel2 = Instagram(
    "finance minister conference",
    "finance minister conference with friends",
    "modi",
    "Delhi"
)

reel2.disliked()
reel1.display_likes()

print(id(reel1))
print(id(reel2))