name_box = []

while True:
    user_do = input("(이름 넣기)/(목록)/(종료): ")
    
    if user_do == "종료":
        print("종료합니다.")
        break
    
    elif user_do == "목록":
        print("저장된 항목들입니다.")
        print("----------")
        for i in name_box:
            i.name_input()
            i.age_input()
            print("----------")
        
    elif user_do == "이름 넣기":
        user_name = input("이름을 입력하시오: ")
        user_age = int(input("나이를 입력하시오: "))
        user_hobby = input("취미를 입력하세요: ")
        
        class name:
            def __init__(self, user_name, usre_age,user_hobby):
                self.name = user_name
                self.age = user_age
                self.hobby = user_hobby
                
            def name_input (self):
                print(f"안녕하세요 {self.name}입니다.")
                
            def age_input(self):
                print(f"나이는{self.age}입니다.")
            
            def hobby_input(self):
                print(f"취미: {self.hobby}")
                    
        new_poeple = name(user_name, user_age)
    
        name_box.append(new_poeple)
    
    