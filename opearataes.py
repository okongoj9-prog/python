grades ={
    "ken":"A",
    "Billy":"C",
    "James":"B",
    "Alvin":"D"
}

student = input("Enter the child name: ")

if student in grades:
    print(f"{student} his grade is {grades[student]}")
else:
    print(f"student is not found")