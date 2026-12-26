n = int(input())
students = []

for i in range(n):
    line = input()
    grade = int(line[-1])
    students.append((line, grade))

for line, grade in students:
    print(line)

print()
for line, grade in students:
    if grade >= 4:
        print(line)
