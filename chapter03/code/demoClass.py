class Developer:
    def __init__(self, name, language):
      self.name = name
      self.lauguage = language
      
    def display_info(self):
        print(f"Developer Name : {self.name}, language : {self.lauguage}")
    
dev = Developer("전우치", "Python")
dev.display_info()