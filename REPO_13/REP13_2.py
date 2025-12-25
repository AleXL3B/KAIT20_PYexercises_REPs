def create_calendar(name, year, amount:int):
    temp: str = ""
    temp1: str = ""
    print(f"Calendar: {name} {year}")
    for i in range(amount):
        if i%7!=0:
            temp=temp+f"{i} "
            if amount-i<=7:
                temp1=temp+f"{i} "
                if i==amount-1:
                    temp1 = temp + f"{i+1} "
        if i%7==0 and i!=0:
            temp = temp + f"{i} "
            print(temp)
            temp=""
    print(temp1)



create_calendar("NNN", 12121, 23)