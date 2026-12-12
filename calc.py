import templates
import ftxtdeps as ftd
import simpsymb as ss

def appLoop():
    ftd.Screen.CLEAR()
    CalcFirstNumber = input("Type in your first number: \n\n")
    if not CalcFirstNumber.replace(".", "", 1).isdigit():
        CalcFirstNumber = float('nan')

    ftd.Screen.CLEAR()
    CalcOperation = input(f"What operation would you like to use?\n\n+ = Addition\n- = Subtraction\n* = Multiplication\n/ = Division\n^ = Exponentiation\nrt = Root\n\n{CalcFirstNumber} ")
    if CalcOperation == "rt":
        CalcOperation = ss.Math.ROOT
    elif CalcOperation not in ["+", "-", "*", "/", "^", ss.Math.ROOT]:
        rerun = input("Error: Your calculation could not be processed. Press ENTER to continue.")
        return
    
    ftd.Screen.CLEAR()
    CalcSecondNumber = input(f"Type in the other number: \n\n{CalcFirstNumber} {CalcOperation} ")
    if not CalcSecondNumber.replace(".", "", 1).isdigit():
        CalcSecondNumber = float('nan')

    ftd.Screen.CLEAR()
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
            elif CalcOperation == ss.Math.ROOT:
                print(f"{CalcFirstNumber}{ss.Math.ROOT}{CalcSecondNumber} = {float(CalcFirstNumber) ** (1 / float(CalcSecondNumber))}")
            else:
                rerun = input("Error: Your calculation could not be processed. Press ENTER to continue.")
        except ValueError:
            rerun = input("Error: Your calculation could not be processed. Press ENTER to continue.")

    

def appInfo():
    return "Calculator"

if __name__ == "__main__":
    appLoop()