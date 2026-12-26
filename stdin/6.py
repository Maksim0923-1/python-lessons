import sys

lines = enumerate(sys.stdin, 1)
comments = filter(lambda pair: pair[1].lstrip().startswith('#'), lines)

for number, line in comments:
    text = line.lstrip(' \t#').rstrip()
    print(f'Line {number}: {text}')
