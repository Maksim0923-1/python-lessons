import sys

heights = [int(line) for line in sys.stdin if line.strip()]

if heights:
    print(sum(heights) / len(heights))
else:
    print(-1)
