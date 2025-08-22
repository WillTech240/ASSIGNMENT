#What's the best subject?
ask_question = str()

user_response = input("what do you think is the best subject? ")
if user_response.strip() == "computer science":
    
    print("Ofcourse computer science is the best subject.")
else:
    print(user_response, "is not the best subject.")
