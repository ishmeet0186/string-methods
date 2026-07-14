#in this code we will write the code about different string methods
#to lower case the string 
def lower_case():
    print("converting to lower case")
    string=input("enter string:")
    s=string.lower()
    
    print(s)
lower_case()
# to upper case the string
def upper_case():
    print("converting to upper case ")
    string=input("enter string:")
    s=string.upper()
    
    print(s)
upper_case()
#to make the first letter capital
def capital_letter():
    print("capitalising the first letter")
    string=input("enter string:")
    s=string.capitalize()
    
    print(s)
capital_letter()
# to swap the case of the string
def swapping_case():
    print("swapping the case")
    string=input("enter string:")
    s=string.swapcase()
   
    print(s)
swapping_case()
#to check whether string is in lower case or not
def lowercase_check():
    print("checking if lower case")
    string=input("enter string:")
    s=string.islower()
    
    print(s)
lowercase_check()
#to check whether the string is in upper case or not 
def uppercase_check():
    print("checking if upper case")
    string=input("enter string:")
    s=string.isupper()
    print(s)
uppercase_check()
#to check if the string is title or not (first letter of every word is capital)
def title_check():
    print("checking if first letter is capital")
    string=input("enter string:")
    s=string.istitle()
    print(s)
title_check()   
# to check if string contains only alphabet or not 
def alphabet_check():
    print("checking if alphabets")
    string=input("enter string:")
    s=string.isalpha()
    print(s)
alphabet_check() 
# checking if string has both alphabets and numericals or not
def alphanumeric_check():
    print("checking if string is alphanumeric")
    string=input("enter string:")
    s=string.isalnum()
    print(s)
alphanumeric_check() 
#checking if string contain only digits or not
def digits_check():
    print("checking if strings contain only digits")
    string=input("enter string:")
    s=string.isdigit()
    print(s)
digits_check() 
#checking if string has space or not
def space_check():
    print("checking if string contain space or not ")
    string=input("enter string:")
    s=string.isspace()
    print(s)
space_check()

