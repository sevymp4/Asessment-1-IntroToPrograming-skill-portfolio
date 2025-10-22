#Exercise 10
    
#The function checks if the number inputted is even or odd.    
def even_or_odd(n):
    if n % 2 == 0:
    #If the number is divided by 2 is 0 then the number is even
        return f"{n} is even."
        #Ir will then print this.
    else:
        return f"{n} is odd."
        #If the number is an odd then this will be printed
        
#The main function is where you input your number.
def main():
    try:
        
        x = int(input("Please enter a number: "))
        #This is where you input in your number
        
        print(even_or_odd(x))
        #It will then print out the variable from x and if it's an odd or an even.
        
    except ValueError:
    #The purpose of this is to tell the user to input the right data type.
        print ("Invalid data type!")
        #If the data type is not an integer, then this will be printed.
        
if __name__ == "__main__":
    main()