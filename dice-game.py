import random

while True:
#asking to roll the dice
      name = input("Roll the dice(y/n)? :").lower()
# if yes
      if name == 'y':
            number=int(input("How many times do you want to roll the dice?":))#asking how many times want to roll the dice
            count = 0
            while number > count:
                  count = count + 1
                  die1 = random.randint(1,6)
                  die2 = random.randint(1,6)
                  print(f" You have rolled a {die1} and a {die2}")#showing the dice
                  print(f" You have rolled the dice {count} times")#showing the number of times dice rolled
      elif name == 'n':
            print("Thanks for playing!")
            break
      else:
            print("Invalid input!")
