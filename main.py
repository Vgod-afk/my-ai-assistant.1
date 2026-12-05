while True:
  try:
  name = input("Как тебя зовут? ")
  age = int(input("Сколько тебе лет? ")) 
    print("Привет,", name) 
  except ValueError:
    print("Ошибка") 
    continue
    
  if age < 18:
    print("Ты ещё несовершеннолетний")
  else:
        print("Ты совершеннолетний")
    f = input("Как дела? ").lower()
  if f == "хорошо":
        print("Рад слышать!")
  elif f == "плохо":
        print("Жаль")
  elif f == "нормально":
        print("Понятно!")
  else:
        print("Услышал")
