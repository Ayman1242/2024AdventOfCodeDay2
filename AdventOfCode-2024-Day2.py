def isSafe(report):
    # Convert and integer cast each report to a list of numbers for easier parsing
    report = list(map(int, report.split(' ')))
    
    # Create a list to represent each change
    diffs = [report[i+1] - report[i] for i in range(len(report)-1)]

    # Check increasing and at most 3
    if all(1 <= d <= 3 for d in diffs):
        return True

    # Check decreasing and at most 3
    if all(-3 <= d <= -1 for d in diffs):
        return True

    return False

# Start a counter
countSafe = 0
with open("input.txt") as f:
    for report in f:
        if isSafe(report):
            countSafe += 1

print(countSafe)