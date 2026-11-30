#  in the name of god
import random
class GuessName:
    NAMEES_LIST=["APPLE", "BANANA", "ORANGE", "PYTHON", "LAPTOP"]
    ATTEMPTS=6
    
    def __init__(self):
         self.get_name=random.choice(self.NAMEES_LIST)
         self.hidden_words = len(self.get_name)*["*"]
         self.attempts = self.ATTEMPTS
    def showname(self):
         name_length=len(self.get_name)
         print("What is this word?")
         print(name_length*"*")
    def guess(self):
         
         guessed_letter=input("enter your letter").upper()
         if len(guessed_letter) != 1:
             print("Please enter only one letter")
             return
         elif guessed_letter in self.get_name:
              for i in range(len(self.get_name)):
                    if self.get_name[i]==guessed_letter:
                          self.hidden_words[i] = self.get_name[i]
              print("".join(self.hidden_words))
         else:
               print("you are wrong")
               self.attempts-=1
     
    def play(self):
          self.showname()
          while "*" in self.hidden_words and self.attempts > 0:
                  self.guess()
          if "*" not in self.hidden_words:
                  print("You Win!")
                                
          if self.attempts==0:
                  print("GAME OVER")
                  print(f"the word was{self.get_name}")

game = GuessName()
game.play()