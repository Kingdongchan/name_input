name_box = []
while True:
    user_do = input("(이름 넣기)/(취미넣기)/(목록)/(종료): ")
    
    if user_do == "종료":
        print("종료합니다.")
        break
    elif user_do == "이름 넣기":
        user_name = input("이름을 입력하시오: ")
        user_age = int(input("나이를 입력하시오: "))

        class name:
            def __init__(self, user_name, usre_age):
                self.name = user_name
                self.age = user_age
                
            def name_input (self):
                print(f"안녕하세요 {self.name}입니다.")
                
            def age_input(self):
                print(f"나이는{self.age}입니다.")
                
        new_poeple = name(user_name, user_age)

        name_box.append(new_poeple)

    elif user_do == "취미넣기":
        class hobby:
            def __init__(self, hobby_name):
                self.hobby_name
