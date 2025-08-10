class Robot:

    def __init__(self , name , talent):
        self.name = name
        self.talent = talent
        
    def intro(self):
        print(f"Hi , I am {self.name}! I can assist you with {self.talent} .")

    def ask(self):
        print("How can I help you today ?")

Robo1 = Robot("Tom" , "Cooking")
Robo2 = Robot("Jerry" , "Running")

Robo1.intro()
Robo2.ask()