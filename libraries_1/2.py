import random
import sys

students = [line.strip() for line in sys.stdin if line.strip()]
random.shuffle(students)

if len(students) > 1:
    for i in range(len(students)):
        print(students[i], '-', students[i - 1])
