classes = int(input())
results = []

for i in range(classes):
    n = int(input())
    grades = []
    for j in range(n):
        name, grade = input().split()
        grades.append(grade)
    results.append(any(grade == '5' for grade in grades))

if all(results):
    print('ДА')
else:
    print('НЕТ')
