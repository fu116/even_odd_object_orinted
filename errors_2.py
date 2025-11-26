def power(n,exp):
    while n<10  and exp>0:
         print(n**exp)
         break
    else:     
     raise ValueError("you have enterd a number grater than 10")
power(12,1)
     