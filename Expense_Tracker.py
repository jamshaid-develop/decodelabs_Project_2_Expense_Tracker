Total=0
while True:
  print("1. enter the amount spent")
  print("2. type 'done'/'exit' to quit")
  print("3. view total amount spent")
  choice=input("enter your choice (1/2/3):")
  try:
    
    if choice == "1":
      user_input = input("enter the amount spent:")
      if int(user_input) <0:
          raise ValueError("invalid input. please enter a Positive number.\n")
      elif not user_input.isdigit():
        raise ValueError("invalid input. please enter a valid digit number.\n")      
      else:
          Spent=int(user_input)
          Total+=Spent
    elif choice == "2":
       user_input = input("type 'done'/'exit' to quit:")
       if user_input.lower() == 'done' or user_input.lower() == 'exit':
        raise SystemExit("Exiting the program. Goodbye!")
        break  
    elif choice == "3":
      print("total amount spent:", Total)
      continue
    else:
      print("invalid choice. please enter 1, 2, or 3.")
      continue   
  except ValueError as e:
    print(e)
    

