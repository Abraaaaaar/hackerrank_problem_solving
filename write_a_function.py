def is_leap(year):
    leap = False
    
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return leap == True
            else:
                return leap == False
        else:
            return leap == True
        
    return leap
    leap = False
    
    # Write your logic here
    if year >= 1900 and year <=10**5:
        if year % 4 == 0 and year % 400 == 0:
            if year % 100 == 0:
                return leap
            else:
                return not leap
        else:
            return leap
    else:
        return leap

year = int(input())