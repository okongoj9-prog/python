from datetime import date

birth = input("Enter you date of birth (YYYY-MM-DD):")

year, month, day = map(int, birth.split("-"))
birthdate = date(year, month, day)
today = date.today()

age = today.year - birthdate.year - ((today.month,today.day) < (birthdate.month, birthdate.day))

print(f"Your are {age} years old.")

doubles = []
for x in range(1, 11):
    doubles.append(x * 2)

print(doubles)

double =[x*2 for x in range(1,11)]
triples =[y*3 for y in range(2,22)]
print(double)
print(triples)