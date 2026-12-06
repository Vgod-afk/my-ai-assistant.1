name = input("Как тебя зовут? ")
age = int(input("Сколько тебе лет? "))  
print("Привет,", name)  
if age < 18:
    print("Ты ещё несовершеннолетний")
else:
    print("Ты совершеннолетний") 
while True:
    f = input("Как дела? ").lower()
  if f == "хорошо":
        print("Рад слышать!") 
  elif f == "плохо":
        print("Жаль")
  elif f == "нормально":
        print("Понятно!")
  elif f == "как меня зовут":
      print("Тебя зовут,",name)
  else:
        print("Услышал") 
   
  if f == "exit":
    print("Выход") 
    break
