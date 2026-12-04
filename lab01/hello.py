from datetime import date

name = input("Атыңызды енгізіңіз: ")
birth_year = int(input("Туған жылыңызды енгізіңіз: "))

current_year = date.today().year
age = current_year - birth_year

print(f"Сәлем, {name}!")
print(f"Жыл соңындағы жасыңыз: {age}")
