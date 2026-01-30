def hotelcost(night):
    return 140*night

def planecost(city):
    if "new york"==city:
        return 670
    elif "ottawa"==city:
        return 676
    
def rentcarcost(days):
    if days>=7:
        return 40*days-50
    elif days>=3:
        return 40*days-20
    else:
        return 40*days
    
def tripcost(city,days,spendingmoney):
    return rentcarcost(days)+hotelcost(days)+planecost(city)+spendingmoney

print("cost of car rent:",rentcarcost(5))

print("cost of plane cost:",planecost("new york"))

print("cost of hotel room:",hotelcost(7))

print("total cost of trip:", tripcost("new york",7,500))
print(tripcost("ottawa",6,500))