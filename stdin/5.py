import sys

print(any(int(x) == 0 for line in sys.stdin for x in line.split()))
