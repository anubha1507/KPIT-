#Lowest Reading in List
def find_lowest_soc(soc_readings):
    lowest= soc_readings[0]
    for num in soc_readings:
        if num < lowest:
            lowest = num
    return lowest

#Highest Reading in List
def find_highest_soc(soc_readings):
    highest=soc_readings[0]
    for num in soc_readings:
        if num>highest:
            highest=num
    return highest

#Count Critical Reading below 20 percent
def count_critical_soc(soc_readings):
    count = 0

    for num in soc_readings:
        if num < 20:
            count += 1

    return count

#Count Normal Reading which is from 20 through 80 percent
def count_normal_soc(soc_readings):
    count=0
    for num in soc_readings:
        if 20<=num<=80:
            count += 1
    return count

#Extract Critical Reading below 20
def extract_critical_soc(soc_readings):
    critical=[]
    for num in soc_readings:
        if num<20:
            critical.append(num)
    return critical

#Count Charging Event, Greater than immediatly previous
def count_charging_events(soc_readings):
    count=0
    for i in range(1,len(soc_readings)):
        if soc_readings[i]>soc_readings[i-1]:
            count+=1
    return count
