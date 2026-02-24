
name=input("enter your first name:").capitalize()
last_name=input("enter your last name :").capitalize()
age=int(input("enter you age :"))
city=input("enter your city :").capitalize()
hobby=input("enter your hobby :").capitalize()

profile_string = """
========== STUDENT PROFILE ==========
"""
print(profile_string)

# Main part of the program
full_name = name + " " + last_name
print("full name :",full_name)
print("age :",age)
print("city :",city)
print("hobby :",hobby)
print("welcome to Python,"+ full_name
      +"!")
profile_string1="""======================================== """
print(profile_string1)


