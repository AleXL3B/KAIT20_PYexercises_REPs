import math
def Calc(Speed, Diameter):
    global time
    if Speed>0 and Diameter>0:
        length= math.pi * Diameter
        time=length/Speed
    else:
        print("Speed and Diameter must be positive.")
        return time
def Calc2(time):
    print(f"Your robot need {time:.2f} hours to finish lap.")
Calc(int(input("Enter the speed: ")), int(input("Enter Diameter: ")))
Calc2(time)
