def salary(exp):
    if exp < 1:
        return 20
    elif exp < 2:
        return 30
    elif exp < 3:
        return 40
    elif exp < 4:
        return 50
    elif exp < 5:
        return 60
    elif exp < 6:
        return 70
    elif exp < 8:
        return 80
    elif exp < 9:
        return 90
exp = int(input("Experice :"))
print("Salary: ",salary(exp))