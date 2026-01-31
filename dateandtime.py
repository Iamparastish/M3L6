import random
import time

def getRandomdate(startdate, enddate):
    print("Printing a random date between", startdate, "and", enddate)
    randomGenrator = random.random()
    dateformat = '%m/%d/%Y'

    starttime = time.mktime(time.strptime(startdate, dateformat))
    endtime = time.mktime(time.strptime(enddate, dateformat))

    randomtime = starttime + randomGenrator * (endtime - starttime)
    randomdate = time.strftime(dateformat, time.localtime(randomtime))
    return randomdate 
# display result
print("Random date:", getRandomdate("1/1/2016", "12/12/2018"))