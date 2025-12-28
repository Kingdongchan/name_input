class name:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def name_input (self):
        print(f"안녕하세요 {self.name}입니다.")
        
    def age_input(self):
        print(f"나이는{self.age}입니다.")
        
p1 = name("김동찬", 27)

p1.name_input()
p1.age_input()