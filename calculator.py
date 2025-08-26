HISTORY_FILE="history.txt"

#define show function
def show_history():
    file=open(HISTORY_FILE,'r')
    lines=file.readlines()
    if len(lines)==0:
        print("No history found")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()

#define clear history function
def clear_history():
    file=open(HISTORY_FILE,'w')#we will open in write mode nd clear the contents
    file.close()
    print("History cleared")

#function to save historu
def save_history(equation,result):
    with open(HISTORY_FILE,'a')as file:#open in append mode to save all changes
        file.write(equation+ "=" +str(result)+ "\n")#making the entries in an eq format like 7+7=14

#function for user input
def calculate(user_input):
    parts=user_input.split()
    if len(parts)!=3:#user must provide 3 inputs wich could be wo numbers with an operator
        print("Invalid input.use foramt:number operator number(e.g:7+7)")
        return None,None
    
    num1=float(parts[0])
    op=parts[1]
    num2=float(parts[2])

    if op=="+":
        result=num1+num2
    elif op=="-":
        result=num1-num2
    elif op=="*":
        result=num1*num2
    elif op=="%":
        if num2==0:
            print("division by zero error")
        else:
            result=num1%num2
    elif op=="/":
        if num2==0:
            print("Division by zero error,Denominator cannot be zero")
            return None,None
        else:
            result=num1/num2
    else:
        print("Invalid opeartor.")
        return
    #for removing trailing zeroes in result we shall convert it into an integer
    if isinstance(result, float) and result.is_integer():
        result = int(result)
    print(f"Result:",{result})
    save_history(user_input,result)   
    return user_input,result  

#main function
def main():
    print("---SIMPLE CALCULATOR(type history,clear or exit)")
    last_equation=None
    last_result=None
    while True:
        user_input=input("Enter calculation (+,-,*,/) or type command(history,save,clear)=")
        if user_input=="exit":
            print("Goodbye")
            break
        elif user_input=="history":
            show_history()
        elif user_input=="clear":
            clear_history()
            last_equation=None#not to store previous results once the history is cleared
            last_result=None#same
        elif user_input=="save":
            if last_equation is not None and last_result is not None:
                save_history(last_equation,last_result)
                print("last calculation saved in history")
            else:
                print("nothing to save yet")
        else:
            equation, result = calculate(user_input)
            if equation is not None and result is not None:
                last_equation = equation
                last_result = result
            
main()
