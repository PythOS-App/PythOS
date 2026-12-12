import templates
import ftxtdeps as ftd

def appLoop():
    ftd.Screen.CLEAR()
    CalcFirstNumber = input("Type in your first number: ")
    CalcOperation = input("What operation would you like to use?\n\n+ = Addition\n- = Subtraction\n* = Multiplication\n/ = Division\n^ = Exponentiation\n\nType in your operation: ")
    CalcSecondNumber = input("Type in the other number: ")
    if CalcOperation == "/" and CalcSecondNumber == 0:
        print(CalcFirstNumber, "/ 0: Error processing (Could not divide by 0.)")
    else:
        try:
            if CalcOperation == "+":
                print(CalcFirstNumber, "+", CalcSecondNumber, "=", float(CalcFirstNumber) + float(CalcSecondNumber))
            elif CalcOperation == "-":
                print(CalcFirstNumber, "-", CalcSecondNumber, "=", float(CalcFirstNumber) - float(CalcSecondNumber))
            elif CalcOperation == "*":
                    print(CalcFirstNumber, "*", CalcSecondNumber, "=", float(CalcFirstNumber) * float(CalcSecondNumber))
            elif CalcOperation == "/":
                    print(CalcFirstNumber, "/", CalcSecondNumber, "=", float(CalcFirstNumber) / float(CalcSecondNumber))
            elif CalcOperation == "^":
                    print(CalcFirstNumber,"^",CalcSecondNumber, "=", float(CalcFirstNumber) ** float(CalcSecondNumber))
            else:
                    rerun = input("Error: Your calculation could not be processed. Press ENTER to continue.")
        except ValueError:
            rerun = input("Error: Your calculation could not be processed. Press ENTER to continue.")
    templates.enterToContinue()    

def appInfo():
    return "Calculator"
