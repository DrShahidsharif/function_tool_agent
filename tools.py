from agents import function_tool, set_tracing_disabled
from dotenv import load_dotenv

set_tracing_disabled(True)

@function_tool
def plus(n1:int, n2:int)-> str:
    """This is plus function
        args:
            n1:int
            n2:int
        return str
    """
    print("plus function called......")
    return f"Your answer is {n1+n2}"

@function_tool
def subtract(n1:int, n2:int)-> str:
    """This is subtract function
        args:
            n1:int
            n2:int
    """
    print("subtract function called......")
    return f"Your answer is {n1-n2}"

@function_tool
def multiply(n1:int, n2:int)-> str:
    """This is multiply function
        args:
            n1:int
            n2:int
    """
    print("multiply functioncalled.....")
    return f"Your multiply answer is {n1*n2}"

@function_tool
def division(n1:int, n2:int)-> str:
    """This is division function
        args:
            n1:int
            n2:int
    """
    print("division function called......")
    return f"Your answer is {n1/n2}"

