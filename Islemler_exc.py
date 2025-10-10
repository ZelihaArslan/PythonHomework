from logging import exception

class CustomExxception(Exception):
  def _init_(self,message):
    print("Custom exc tetiklendi")
    super()._init_(message)

"""
kullanıcıdan input alan fonk
her için ayrı fonk

main():

input 
sum
"""

def get_user_input():
  try:
    num1 = int(input("Sayi : "))
    num2 = int(input("Sayi : "))
    return num1,num2
  except ValueError as ve:
    print("Litfen bir sayi girin ...") 

def add(num1,num2):
  return num1 + num2

def sub(num1,num2):
  return num1 - num2

def mul(num1,num2):
  return num1 * num2

def div(num1,num2):
  return num1 / num2
def main(enter_input,add,sub,mul,div):
  try:
    num1,num2 = enter_input()
    print(add(num1,num2))
    print(sub(num1,num2))
    print(mul(num1,num2))
    print(div(num1,num2))
  except ValueError as ve:
    print(ve) 
  except CustomExxception as cex:
    print(cex)
  #except Exception as ex:
    #print(ex)

main(get_user_input,add,sub,mul,div)