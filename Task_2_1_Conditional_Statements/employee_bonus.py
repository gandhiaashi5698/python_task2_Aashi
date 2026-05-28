years = int(input("Enter years of service: "))
salary = int(input("Enter salary: "))

if years >= 5:
    if salary >= 30000:
        print("Eligible for bonus")
    else:
        print("Salary criteria not met")
else:
    print("Not eligible for bonus")