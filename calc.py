
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def divide(n1, n2):
    return n1 / n2
def multiply(n1, n2):
    return  n1 * n2


operations = {
    "+" : add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# def operation (num1, num2, sym,):
#     result = operations[sym](num1, num2)
#     return result

def caculator():
    accumulate = True
    num1 = float(input("First number: "))
    while accumulate := True:
        for symbol in operations:
            print(symbol)
        sym = input("pick an operation: ")
        num2 = float(input("Second number: "))
        answer = operations[sym](num1, num2)
        print (f'{num1} {sym} {num2} = {answer}')
        keep_ans = input("\nWould you like to continue working on this number?\nType Y or N: ").upper()
        if keep_ans != "N":
            num1 = answer
        else:
            accumulate = False
            print("\n" * 20)
            caculator()

caculator()
