days_in_month = [0,31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def is_leap_year(yesar):
    if(year%4==0 and (year%100!=0 or year%400==0)):
        return True

def month_days(year, month):
    if month < 1 or month > 12:
        return "Invalid month"
    if is_leap_year(year):
        print(f"{year} is a leap year")
        if month == 2:
            return 29
        else:
            return days_in_month[month] 
    else:
        print(f"{year} is not a leap year")
        return days_in_month[month]
               
    
year=int(input("Enter year: "))
month=int(input("Enter month: "))
print(month_days(year, month))