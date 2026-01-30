import random
import time 
def getrandomdate(startdate,enddate):
    print("printing random date between ",startdate,"and ",enddate)
    randomgenerator=random.random()
    dateformat='%m/%d/%Y'

    starttime=time.mktime(time.strptime(startdate,dateformat))
    endtime=time.mktime(time.strptime(enddate,dateformat))

    randomtime=starttime+randomgenerator*(endtime-starttime)
    randomdate=time.strftime(dateformat,time.localtime(randomtime))
    return randomdate

print("random date=",getrandomdate("1/1/2014","2/28/2014"))