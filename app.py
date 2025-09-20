
from fastapi import FastAPI
import uvicorn
#import sys

app = FastAPI()

#create endpoint
@app.get("/add")
def add(x,y):
    return int(x) + int(y)
@app.get("/subtract")
def subtract(x,y):
    return float(x)-float(y)


if __name__=="__main__":
    uvicorn.run(app, host="0.0.0.0", port="9321")

'''if __name__ == "__main__":
    choice = sys.argv[1]
    x = sys.argv[2]
    y = sys.argv[3]

    if choice.upper() == "ADD":
        result = add(x,y)
        print(f"Sum of {x} and {y} is: {result}")
    elif choice.upper() == "SUBRACT":
        result = subtract(x,y)
        print(f"Diferrence of {x} and {y} is: {result}")
    else:
        print(f"Invalid Input")
'''
#x= int(input("Give x value: "))

#y= int(input("Give Y value: "))

#print (add(x,y))