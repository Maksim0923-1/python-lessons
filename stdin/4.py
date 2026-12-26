import sys

comments = filter(lambda line: line.lstrip().startswith('#'), sys.stdin)
print(sum(1 for line in comments))
