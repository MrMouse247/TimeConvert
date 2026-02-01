##Time Convert
##A Python Refresher for me
import math
import datetime

def time() :
    while (True) :
        time = input('Enter a time in the format HH:MM \n')
        try:
            h, min = map(int, time.split(':'))
        except:
            print("Error! Please Try Again!")
            exit(1)
        if (0 <= h <= 24) and (0 <= min <= 59) :
            break
        else :
            print("Incorrect Format! Try Again.")
        
    zones = ["E", "C", "M", "P"]
    while (True) :
        timezone = input('Enter the original timezone as E for Eastern, C for Central, M for Mountain, or P for Pacific ')
        
        if timezone in zones :
            break
        else:
            print("Incorrect Format! Try Again.")
    
    while (True) :
        newtimezone = input('Enter the new timezone as E for Eastern, C for Central, M for Mountain, or P for Pacific ')
        
        if newtimezone in zones :
            break
        else:
            print("Incorrect Format! Try Again.")

    e = 0
    c = 1
    m = 2
    p = 3

    
    match timezone:
        case "E":
            match newtimezone:
                case "E":
                    newtime = e
                    origtime = e
                    dif = origtime - newtime
                case "C":
                    newtime = c
                    origtime = e
                    dif = origtime - newtime
                case "M":
                    newtime = m
                    origtime = e
                    dif = origtime - newtime
                case "P":
                    newtime = p
                    origtime = e
                    dif = origtime - newtime
                    ## 0 - 3  = -3 hour diff
                case _:
                    dif = 99
        case "C":
            match newtimezone:
                case "E":
                    newtime = e
                    origtime = c
                    dif = origtime - newtime
                    ## 1 - 0 = 1 hour diff
                case "C":
                    newtime = c
                    origtime = c
                    dif = origtime - newtime
                case "M":
                    newtime = m
                    origtime = c
                    dif = origtime - newtime
                case "P":
                    newtime = p
                    origtime = c
                    dif = origtime - newtime
                case _:
                    dif = 99
        case "M":
            match newtimezone:
                case "E":
                    newtime = e
                    origtime = m
                    dif = origtime - newtime
                case "C":
                    newtime = c
                    origtime = m
                    dif = origtime - newtime
                case "M":
                    newtime = m
                    origtime = m
                    dif = origtime - newtime
                case "P":
                    newtime = p
                    origtime = m
                    dif = origtime - newtime
                case _:
                    dif = 99
        case "P":
            match newtimezone:
                case "E":
                    newtime = e
                    origtime = p
                    dif = origtime - newtime
                case "C":
                    newtime = c
                    origtime = m
                    dif = origtime - newtime
                case "M":
                    newtime = m
                    origtime = m
                    dif = origtime - newtime
                case "P":
                    newtime = p
                    origtime = m
                    dif = origtime - newtime
                case _:
                    dif = 99
        case _:
                    dif = 99

    if (dif == 99) :
        print("Error occured, please try again!")
    else:
        newtimep = h + dif
        if (newtimep <= 0) :
            newtimep = 12 + newtimep 
        print("Time in", newtimezone, "is", newtimep, ":", min)
        


def main():
    time()

if __name__ == "__main__":
    main()
