import sys

if len(sys.argv) > 1:
    scores = [float(x) for x in sys.argv[1:]]
else:
    scores = [50, 60, 70, 80, 90]
    print("No input given, using default scores:", scores)

total = sum(scores)
average = total / len(scores)

print("Scores:", scores)
print("Sum of Scores:", total)
print("Average of Scores:", average)

maxn = max(scores)
minn = min(scores)

print("Minimum =", minn)
print("Maximum =", maxn)
